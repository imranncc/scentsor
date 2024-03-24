function checkSchedule()
m = buildDisplay();
original = [m.Parameters.Value];
s = runDisplay(m,[1 0;0 1;0 0],[1 1],1);
assert(abs(s(1,2)-(1-2/exp(1)))<2e-7);
assert(s(2,2)>s(1,2) && s(2,1)<s(1,1),'Needle should rise after switch-off');
assert(abs(s(2,4)-s(1,3))<2e-7 && s(3,4)<s(2,4));
assert(isequal(original,[m.Parameters.Value]));
assert(all(runDisplay(m,[0 0],[2 1],0.25)==0));
rejected = false;
try
    runDisplay(m,[1 2],[1 1],1);
catch exception
    rejected = contains(lower(exception.message),'binary') || contains(exception.message,'0');
end
assert(rejected,'Nonbinary command accepted');
fprintf('After switch-off gauge %.8f needle %.8f\n',s(2,1),s(2,2));
end
