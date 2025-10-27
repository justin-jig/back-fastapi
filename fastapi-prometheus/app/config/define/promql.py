pushNodeCpuUsage="sum(rate(container_cpu_usage_seconds_total{node=masternode1, image!="", cluster=""}[30s])) by (pod)"
test = 'node_cpu_seconds_total'