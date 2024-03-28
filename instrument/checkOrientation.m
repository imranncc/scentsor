function checkOrientation(rows)
%CHECKORIENTATION Independently check which readings tell wiring orders apart.
if nargin==0
    rows = readtable('grid.csv','TextType','string');
end
for name = ["step" "reverse" "stair"]
    block = rows(string(rows.experiment)==name,:);
    swapped = [4:7 0:3 8:11 16:19 12:15];
    for i = 0:19
        one = block(block.setting==i,:);
        two = block(block.setting==swapped(i+1),:);
        assert(height(one)==12 && isequal(one.command,two.command));
        assert(max(abs(one.screen-two.screen))<2e-7);
        if swapped(i+1)~=i
            assert(max(abs(one.gauge-two.gauge))>0.05);
        end
    end
end
disp('All three commands preserve the visible swap symmetry');
end
