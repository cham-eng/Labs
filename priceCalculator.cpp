#include <iostream>
#include <string>

using namespace std;

void squareFeetcalculator() {
    string name;
    double length = 0;
    double height = 8.0;
    double area = 0;
    const double pricePSF = 2.5;
    int gallons = 0;

    cout << "What is the total length (ft) of the room? \n";
    cin >> length;
    cout << "What is the height of the room? standardized 8ft \n";
    cin >> height;

    area = length * height;
    cout << "The area of the room is: " << area << " square feet." << endl;
    cout << "The price to paint the room is: $" << area * pricePSF << endl;

    gallons = area / 350;
    cout << "The number of gallons needed to paint the room is: " << gallons << endl;
}

int main() {

        string name;
        double length = 0;
        double height = 8.0;
        double area = 0;
        const double pricePSF = 2.5;

        squareFeetcalculator();


  return 0;
}
