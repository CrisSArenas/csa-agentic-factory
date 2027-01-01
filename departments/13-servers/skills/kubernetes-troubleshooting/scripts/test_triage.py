# Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
import unittest

from triage import triage


def pod(name, labels=None, phase="Running", state=None, last=None, ready=False, restarts=0, conditions=(), memory="128Mi"):
    return {"metadata": {"name": name, "labels": labels or {}},
            "spec": {"containers": [{"name": "app", "resources": {"requests": {"memory": memory} if memory else {}}}]},
            "status": {"phase": phase, "conditions": list(conditions), "containerStatuses": [
                {"name": "app", "image": "shop/app:1", "ready": ready, "restartCount": restarts,
                 "state": state or {"running": {}}, "lastState": last or {}}]}}


def look(**data):
    return [(level, target, problem) for level, target, problem, _ in triage(data, "shop")]


class Triage(unittest.TestCase):
    def test_healthy_pod_is_quiet(self):
        self.assertEqual(look(pods=[pod("ok", ready=True)]), [])

    def test_out_of_memory(self):
        bad = pod("cart", state={"waiting": {"reason": "CrashLoopBackOff"}}, last={"terminated": {"reason": "OOMKilled", "exitCode": 137}}, restarts=6)
        level, target, problem = look(pods=[bad])[0]
        self.assertEqual((level, target), ("HIGH", "pod/cart"))
        self.assertIn("OOMKilled", problem)
        self.assertIn("6 restarts", problem)

    def test_next_command_shows_the_container_that_died(self):
        bad = pod("cart", state={"waiting": {"reason": "CrashLoopBackOff"}}, last={"terminated": {"reason": "Error", "exitCode": 1}}, restarts=2)
        self.assertIn("--previous", triage({"pods": [bad]}, "shop")[0][3])

    def test_no_node(self):
        bad = pod("big", phase="Pending", conditions=[{"type": "PodScheduled", "status": "False", "message": "0/3 nodes: Insufficient cpu"}])
        self.assertIn("Insufficient cpu", look(pods=[bad])[0][2])

    def test_image(self):
        bad = pod("web", phase="Pending", state={"waiting": {"reason": "ImagePullBackOff"}})
        self.assertIn("ImagePullBackOff", look(pods=[bad])[0][2])

    def test_service_with_wrong_labels(self):
        service = {"metadata": {"name": "web"}, "spec": {"selector": {"app": "web"}}}
        found = look(pods=[pod("web-1", {"app": "webb"}, ready=True)], services=[service], endpointslices=[])
        self.assertIn("no pod has the labels app=web", found[0][2])

    def test_service_with_some_bad_addresses(self):
        service = {"metadata": {"name": "web"}, "spec": {"selector": {"app": "web"}}}
        part = {"metadata": {"labels": {"kubernetes.io/service-name": "web"}},
                "endpoints": [{"conditions": {"ready": True}}, {"conditions": {"ready": False}}]}
        found = look(pods=[], services=[service], endpointslices=[part])
        self.assertEqual(found, [("MEDIUM", "service/web", "1 of 2 addresses are ready")])

    def test_unreadable_services_are_not_reported_as_broken(self):
        self.assertEqual(look(pods=[], services=[{"metadata": {"name": "web"}, "spec": {"selector": {"a": "b"}}}], endpointslices=None), [])

    def test_node_and_rollout(self):
        node = {"metadata": {"name": "n1"}, "status": {"conditions": [{"type": "Ready", "status": "Unknown"}, {"type": "DiskPressure", "status": "False"}]}}
        rollout = {"metadata": {"name": "web"}, "status": {"conditions": [{"type": "Progressing", "status": "False", "reason": "ProgressDeadlineExceeded"}]}}
        found = look(pods=[], nodes=[node], deployments=[rollout])
        self.assertEqual({f[1] for f in found}, {"node/n1", "deployment/web"})

    def test_finished_job_is_quiet(self):
        self.assertEqual(look(pods=[pod("job", phase="Succeeded", state={"terminated": {"exitCode": 0}})]), [])


if __name__ == "__main__":
    unittest.main()
