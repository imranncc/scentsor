function cases = nativeCases()
%NATIVECASES Fixed commands independent of the Python reference file.
cases = {
    'hold',    'AAAAAAAA', 1,   2,   1
    'pulse',   'AA-A----', 1,   2,   1
    'reverse', 'AA-A----', 2,   1,   1
    'repeat',  'AA-A----', 1,   1,   1
    'relay',   'ABAB+---', 0.5, 2,   1
    'mirror',  'BABA+---', 2,   0.5, 1
    'fast',    '-A+BBA--', 0.5, 1,   0.25
    'idle',    '--------', 1,   1,   1
};
end
