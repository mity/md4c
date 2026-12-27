#!/usr/bin/env python3

import os
import sys
from prog import Prog

if __name__ == '__main__':
    program = os.path.abspath(sys.argv.pop(1))
    if os.name == 'nt' and not program.lower().endswith('.exe'):
        program += '.exe'
    Prog(program,'-v').to_html('')
    Prog(program,'--help').to_html('')
    Prog(program,'-f --html-title=title --html-css=style.css').to_html('')
    Prog(program,'-fx --html-title=title --html-css=style.css').to_html('')
    Prog(program,'-s').to_html('')
    Prog(program,'--fverbatim-entities').to_html('')
    Prog(program,'--commonmark').to_html('')
    Prog(program,'--gfm').to_html('')
    Prog(program,'--fno-html-blocks').to_html('')
    Prog(program,'--fno-html-spans').to_html('')
    Prog(program,'--fno-html').to_html('')
    Prog(program,'--fno-indented-code').to_html('')
    Prog(program,'--fpermissive-atx-headers').to_html('')
    Prog(program,'-?').to_html('')
    Prog(program,'--replay-fuzz').to_html('')
    Prog(program,'input extra').to_html('')
    Prog(program,'-').to_html('')
    Prog(program,'--').to_html('')
    Prog(program,'-o').to_html('')
    Prog(program,'--output').to_html('')
    Prog(program,'--?').to_html('')
