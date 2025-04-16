## Overview
This directory contains the configurations and execution files needed to run `autoplex` on various materials. Two different workflow approaches are demonstrated here:
1. **YAML-based workflow**: This approach relies on the `RssMaker` class interface, which internally creates a flow consisting of one `initial_rss` job and one `do_rss_iterations` job. By simply defining parameters via a YAML file, you initiate and parameterize the entire RSS workflow in a straightforward manner.
2. **Customized jobs workflow**: Instead of relying on `RssMaker`, this approach allows users to directly define any number of `initial_rss` and `do_rss_iterations` jobs to form a custom flow. This provides greater flexibility in shaping the workflow to meet specific requirements.

In practice, both approaches yield equivalent results. The difference lies only in the level of customization and control over the workflow structure.

## Materials and Workflows
- **YAML-based approach**:  
  Used for the following materials:
  - **Si**
  - **TiO2**
  - **TiOx**
  - **GST**
  - **IST**
  
- **Customized jobs approach**:  
  Used for the following materials:
  - **SiO2**
  - **H2O**

## High-Throughput Management Methods
`autoplex` supports two methods for high-throughput computation and job management:

1. **fireworks**:  
   Used on our local cluster for all materials **except** GST and IST.
   
2. **jobflow-remote**:  
   Used for running RSS calculations of GST and IST materials on the Archer2 supercomputer.

Both `fireworks` and `jobflow-remote` provide different interfaces for defining, managing, and executing workflows, but neither affects the final results produced by the workflow.
