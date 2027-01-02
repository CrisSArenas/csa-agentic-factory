# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import unittest

import policy_check


def found(*statements):
    return policy_check.check({"Statement": list(statements)})


def allow(action, resource="*", **more):
    return {"Effect": "Allow", "Action": action, "Resource": resource, **more}


GITHUB = {"Federated": "arn:aws:iam::111122223333:oidc-provider/token.actions.githubusercontent.com"}


def trust(condition):
    return {"Effect": "Allow", "Action": "sts:AssumeRoleWithWebIdentity", "Principal": GITHUB, "Condition": condition}


class PolicyCheck(unittest.TestCase):
    def test_administrator(self):
        self.assertEqual(found(allow("*"))[0][0], "CRITICAL")

    def test_small_policy_is_quiet(self):
        self.assertEqual(found(allow(["s3:GetObject"], "arn:aws:s3:::b/*")), [])
        self.assertEqual(found({"Effect": "Deny", "Action": "*", "Resource": "*"}), [])

    def test_pass_role_over_two_statements(self):
        result = found(allow(["s3:*", "lambda:*"]), allow("iam:PassRole"))
        self.assertEqual(result[0][0:2], ("CRITICAL", 2))
        self.assertIn("lambda:createfunction", result[0][2])

    def test_pass_role_with_names_or_service_is_quiet(self):
        self.assertEqual(found(allow("lambda:CreateFunction", "arn:x"), allow("iam:PassRole", "arn:aws:iam::1:role/shop")), [])
        self.assertEqual(found(allow("iam:PassRole", Condition={"StringEquals": {"iam:PassedToService": "lambda.amazonaws.com"}})), [])

    def test_strong_action_by_pattern(self):
        self.assertTrue(any("writes its own rights" in f[2] for f in found(allow("iam:Put*"))))

    def test_strong_action_on_all_roles_of_the_account(self):
        self.assertEqual(found(allow("iam:PutRolePolicy", "arn:aws:iam::111122223333:role/*"))[0][0], "HIGH")
        self.assertEqual(found(allow("iam:PutRolePolicy", "arn:aws:iam::111122223333:role/shop")), [])

    def test_a_condition_makes_it_smaller_but_not_silent(self):
        self.assertEqual(found(allow("iam:PutRolePolicy", Condition={"StringEquals": {"aws:RequestedRegion": "us-east-1"}}))[0][0], "MEDIUM")

    def test_open_resource(self):
        everybody = {"Effect": "Allow", "Principal": "*", "Action": "s3:GetObject", "Resource": "arn:aws:s3:::b/*"}
        self.assertEqual(found(everybody)[0][0], "CRITICAL")
        self.assertEqual(found({**everybody, "Condition": {"StringEquals": {"aws:PrincipalOrgID": "o-1"}}})[0][0], "MEDIUM")

    def test_github_trust(self):
        host = "token.actions.githubusercontent.com"
        self.assertEqual(found(trust({"StringEquals": {f"{host}:aud": "sts.amazonaws.com"}}))[0][0], "CRITICAL")
        self.assertEqual(found(trust({"StringLike": {f"{host}:sub": "repo:corp/*"}}))[0][0], "HIGH")
        self.assertEqual(found(trust({"StringEquals": {f"{host}:sub": "repo:corp/shop:environment:production"}})), [])

    def test_supplier_without_external_id(self):
        supplier = {"Effect": "Allow", "Action": "sts:AssumeRole", "Principal": {"AWS": "arn:aws:iam::444455556666:root"}}
        self.assertEqual(found(supplier)[0][0], "MEDIUM")
        self.assertEqual(found({**supplier, "Condition": {"StringEquals": {"sts:ExternalId": "x"}}}), [])


if __name__ == "__main__":
    unittest.main()
