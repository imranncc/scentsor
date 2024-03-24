function checkParity(t)
if nargin==0
    t = simulatePanel();
end
fprintf('Max errors: %.10g %.10g %.10g %.10g\n',verifyParity(t));
for i = 1:3
    wrong = t;
    expected = 'Display:Parity';
    if i==1
        wrong.tick(1) = 9;
        expected = 'Display:Keys';
    elseif i==2
        wrong.needle(3) = wrong.needle(3)+1e-4;
    else
        wrong.gauge(8) = NaN;
    end
    caught = false;
    try
        verifyParity(wrong);
    catch exception
        caught = strcmp(exception.identifier,expected);
    end
    assert(caught,'Invalid result passed comparison');
end
end
