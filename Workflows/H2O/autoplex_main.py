from jobflow import Flow
from autoplex.auto.rss.flows import RssMaker
from fireworks import LaunchPad
from jobflow.managers.fireworks import flow_to_workflow
from ase.build import molecule
import numpy as np
from ase.io import write

h2o = molecule('H2O')
h2o.arrays['fragment_id'] = np.array([0, 0, 0])
h2o.cell = np.ones(3) * 20
write('h2o.xyz', h2o)

config_file = '/path/to/rss_h2o_config.yaml'

rss_job = RssMaker(name='ml-driven rss: round 0').make(config_file=config_file)

flow = Flow(rss_job)
wf = flow_to_workflow(flow)
lpad = LaunchPad.auto_load()
lpad.add_wf(wf)
