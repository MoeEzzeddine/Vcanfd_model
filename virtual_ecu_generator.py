# virtual_ecu_generator.py
# Python script to generate SystemC/TLM code from a YAML spec

import yaml
from jinja2 import Environment, FileSystemLoader
import os

def load_yaml(filepath):
    with open(filepath, 'r') as file:
        return yaml.safe_load(file)

def render_template(template_name, context, output_path):
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template(template_name)
    output = template.render(context)
    with open(output_path, 'w') as f:
        f.write(output)

def generate_systemc_code(yaml_spec):
    peripheral = yaml_spec['peripheral']
    registers = yaml_spec['registers']

    os.makedirs('output', exist_ok=True)

    context = {
        'module_name': peripheral['name'],
        'registers': registers,
        'peripheral': peripheral
    }

    # Generate peripheral files
    render_template('module.h.jinja', context, f"output/{peripheral['name'].lower()}.h")
    render_template('module.cpp.jinja', context, f"output/{peripheral['name'].lower()}.cpp")
    # Generate main and CMake
    render_template('main.cpp.jinja', context, "output/main.cpp")
    render_template('CMakeLists.txt.jinja', context, "output/CMakeLists.txt")
    # Generate testbench files (using a generic Testbench context)
    tb_context = {'module_name': 'Testbench', 'registers': yaml_spec['registers']}
    render_template('testbench.h.jinja', tb_context, "output/testbench.h")
    render_template('testbench.cpp.jinja', tb_context, "output/testbench.cpp")


if __name__ == '__main__':
    spec = load_yaml('canfd_peripheral.yaml')
    generate_systemc_code(spec)
    print("SystemC code generated in /output . . DONE")
