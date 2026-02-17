from importlib import resources as impresources
from . import grammars

inp_file = impresources.files(grammars) / 'ksql.lark'
with inp_file.open(mode="r") as f:
    KSQL_GRAMMAR = f.read()