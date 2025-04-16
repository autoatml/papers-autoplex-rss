from jobflow import run_locally, Flow, job, Response
import sys
from autoplex.auto.rss.flows import initial_rss, do_rss_iterations
import time
from fireworks import LaunchPad
from jobflow import SETTINGS
from jobflow.managers.fireworks import flow_to_workflow
from ase.data import atomic_numbers, covalent_radii

'''
Our workflow can be initiated either through a YAML file or by customizing it 
using the basic  `initial_rss` and  `do_rss_iterations` jobs. In this case, 
the latter approach has been used.
'''

# Initialize parameters
custom_incar = {'KPAR': 8,
            'NCORE': 16,
            'LSCALAPACK': '.FALSE.',
            'LPLANE': '.FALSE.',
            'ISMEAR': 0,
            'SIGMA': 0.1,                                  
            'PREC': 'Accurate',
            'ADDGRID': '.TRUE.',
            'EDIFF': 1E-6, 
            'NELM': 250,
            'LWAVE': '.FALSE.',
            'LCHARG': '.FALSE.',
            'ALGO': 'normal',
            'AMIX': None,
            'LREAL': '.FALSE.',
            'ISYM': None,
            'ENCUT': 900.0,
            'KSPACING': 0.23,
            'GGA': None,
            'AMIX_MAG': None,
            'BMIX': None,
            'BMIX_MAG': None,
            'ISTART': None,
            'LMIXTAU': None,
            'NBANDS': None,
            'NELMDL': None,
            'METAGGA':'SCAN',
            'LASPH': '.TRUE.',
            }
o_radii = covalent_radii[atomic_numbers['O']]
si_radii = covalent_radii[atomic_numbers['Si']]          
cutoff_2b = 9*(o_radii*2/3+si_radii/3)
cutoff_soap = 4.5*(o_radii*2/3+si_radii/3)

twob={"cutoff": cutoff_2b,
      "n_sparse": 15,
      "theta_uniform": 1.0}
soap={"l_max": 6,
      "n_max": 12,
      "atom_sigma": 0.5,
      "n_sparse": 3000,
      "cutoff": cutoff_soap}
general={"three_body": False}
minsep='1.5 Si-Si=2.7-3.0 Si-O=1.3-1.6 O-O=2.28-2.58'
buildcell_options = [{"SPECIES": "Si%NUM=1,O%NUM=2",
                  'NFORM': '{2,4,6,8}',
                  'SYMMOPS': '1-4',
                  'MINSEP': minsep,},
                  {"SPECIES": "Si%NUM=1,O%NUM=2",
                  'NFORM': '{3,5,7}',
                  'SYMMOPS': '1-4',
                  'MINSEP': minsep,},
                  ]

# Custom workflow
do_initial_rss = initial_rss(
                  tag="SiO2",
                  generated_struct_numbers=[8000, 2000],
                  num_of_initial_selected_structs=[80, 20],
                  buildcell_options=buildcell_options, 
                  num_processes_buildcell=128,
                  initial_selection_enabled=True,
                  bcur_params=None,
                  e0_spin=False,
                  isolatedatom_box=[20.0, 20.0, 20.0],
                  include_isolated_atom=True,
                  include_dimer=True,
                  dimer_box=[20.0, 20.0, 20.0],
                  dimer_range=[1, 5],
                  dimer_num=41,
                  custom_incar=custom_incar,
                  config_type='initial',
                  vasp_ref_file="vasp_ref.extxyz",
                  rss_group="traj",
                  test_ratio=0,
                  regularization=True,
                  retain_existing_sigma=True,
                  scheme = "linear-hull",
                  distillation=False,
                  force_max=500,
                  pre_database_dir=None,
                  mlip_type="GAP",
                  ref_energy_name="REF_energy",
                  ref_force_name="REF_forces",
                  ref_virial_name="REF_virial",
                  auto_delta=True,
                  num_processes_fit=32,
                  twob=twob,
                  soap=soap,
                  general=general,
                  )

do_rss_atom = do_rss_iterations(
                        input=do_initial_rss.output,
                        generated_struct_numbers=[8000,2000],
                        num_of_initial_selected_structs=None,
                        tag="SiO2",
                        buildcell_options=buildcell_options,
                        num_processes_buildcell=128,
                        initial_selection_enabled=False,
                        rss_selection_method='bcur2i',
                        num_of_rss_selected_structs=100,
                        bcur_params={"bolt_max_num": 2500},
                        random_seed=None,
                        e0_spin=False,
                        include_isolated_atom=False,
                        include_dimer=False,
                        custom_incar=custom_incar,
                        vasp_ref_file="vasp_ref.extxyz",
                        rss_group="traj",
                        test_ratio=0,
                        regularization=True,
                        retain_existing_sigma=True,
                        scheme = "linear-hull",
                        distillation=False,
                        force_max=500,
                        mlip_type="GAP",
                        ref_energy_name="REF_energy",
                        ref_force_name="REF_forces",
                        ref_virial_name="REF_virial",
                        auto_delta=True,
                        num_processes_fit=32,
                        scalar_pressure_method="uniform",
                        scalar_pressure_low=0,
                        scalar_pressure_high=50,
                        max_steps=200,
                        force_tol=0.01,
                        stress_tol=0.01,
                        hookean_repul=True,
                        hookean_paras={(8, 8): (1000, 1.6),
                                       (8, 14): (1000, 1.0),
                                       (14, 14): (1000, 2.2),},
                        keep_symmetry=False,
                        write_traj=True,
                        num_processes_rss=128,
                        stop_criterion=0.0000001,
                        max_iteration_number=30,
                        num_groups=7,
                        config_types=["traj_early", "traj"],
                        initial_kt=0.3,
                        current_iter_index=1,
                        twob=twob,
                        soap=soap,
                        general=general,
                        )

flow = Flow([do_initial_rss, do_rss_atom], output=do_rss_atom.output)
wf = flow_to_workflow(flow) 
lpad = LaunchPad.auto_load()
lpad.add_wf(wf)
