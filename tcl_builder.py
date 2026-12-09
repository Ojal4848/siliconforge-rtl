# tcl_builder.py - Portable Vivado Project Generator
import os

def create_synthesis_tcl(top_module="top_module"):
    # Use relative filenames so run_synth.tcl works identically on Render Linux AND your Windows PC
    tcl_content = f"""# Create or overwrite Vivado Project cleanly
create_project -force agent_project ./agent_project -part xcku035-fbva900-2-e

# Import design file from the active workspace directory
if {{[file exists "design.sv"]}} {{
    add_files -norecurse "design.sv"
    set_property file_type {{SystemVerilog}} [get_files "design.sv"]
}}

# Import testbench into Vivado Simulation Sources
if {{[file exists "tb_design.sv"]}} {{
    add_files -fileset sim_1 -norecurse "tb_design.sv"
    set_property file_type {{SystemVerilog}} [get_files "tb_design.sv"]
}}

# Explicitly assign top module and update compile order
set_property top {top_module} [current_fileset]
set_property top tb_design [get_filesets sim_1]
update_compile_order -fileset sources_1
update_compile_order -fileset sim_1

# Run Synthesis
synth_design -top {top_module} -part xcku035-fbva900-2-e

# Write Out PPA Metric Reports
report_utilization -file utilization.rpt
report_timing_summary -file timing.rpt

# Save the project state
save_project_as -force agent_project ./agent_project

# Automatically open the Elaborated RTL Schematic in Vivado GUI
catch {{synth_design -rtl -name rtl_1}}
"""
    with open("run_synth.tcl", "w") as f:
        f.write(tcl_content)
