#include <iostream>
#include <fstream>
#include <string>

int main(){
    std::ifstream Actions("code.txt");
    int curr_dial = 50;
    int code = 0;
    std::string Action_text;
    while (std::getline(Actions, Action_text)){
        if (Action_text[0] == 'R'){
            curr_dial += std::stoi(Action_text.substr(1));
            curr_dial = curr_dial % 100;
        }
        else if (Action_text[0] == 'L'){
            curr_dial -= std::stoi(Action_text.substr(1));
            curr_dial = curr_dial % 100;
        }
        if (curr_dial == 0){
            code++;
        }
    } 
    std::cout << code;
    Actions.close();
    return 0;
}
