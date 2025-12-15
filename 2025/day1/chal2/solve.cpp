#include <iostream>
#include <fstream>
#include <string>
#include <cmath>

int main(){
    std::ifstream Actions("data.txt");
    int curr_dial{50};
    int code{0};
    int delta{0};
    int next_dial{0};
    std::string Action_text;
    while (std::getline(Actions, Action_text)){
        int curr_action{std::stoi(Action_text.substr(1))};       
        code+=std::abs(std::floor((float)curr_action/100));
        curr_action=curr_action%100;
        if (Action_text[0] == 'R'){
            delta=curr_action;
        }
        else if (Action_text[0] == 'L'){
            delta= -curr_action;
            }
       next_dial = curr_dial+delta;
       if (curr_dial!=0) {
           if (next_dial<=0 || next_dial >= 100) code++;
        }
       //----------------------------
       curr_dial = next_dial % 100;
       if (curr_dial < 0) curr_dial += 100;
    }
    std::cout << code << std::endl;
    Actions.close();
    return 0;
}
