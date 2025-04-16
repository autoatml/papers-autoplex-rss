from autoplex.auto.rss.flows import RssMaker
from jobflow_remote import submit_flow
 
job = RssMaker().make(config_file='/path/to/rss_gst_config.yaml')

resources = {"nodes": 1, "partition": "standard", "ntasks_per_node":128, "cpus_per_task":1, "qos": "standard" , "time": "05:00:00", "account": ""}

print(submit_flow(job, worker="autoplex_archer2_worker", resources=resources, project="autoplex_jobflow_archer2"))

