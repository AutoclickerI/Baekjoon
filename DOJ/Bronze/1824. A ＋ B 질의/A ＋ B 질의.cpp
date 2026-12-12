#include <vector>

std::vector<int> sA, sB;

void initialize(std::vector<int> A, std::vector<int> B){
    sA=A;sB=B;
}

int answer_question(int i, int j){
    return sA[i]+sB[j];
}