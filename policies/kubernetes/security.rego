package kubernetes.security

default allow = false

allow {
  input.kind == "Deployment"
  containers := input.spec.template.spec.containers
  not containers_violate(containers)
}

containers_violate(containers) {
  container := containers[_]
  not container.securityContext.runAsNonRoot
}

containers_violate(containers) {
  container := containers[_]
  not container.resources.limits
}
