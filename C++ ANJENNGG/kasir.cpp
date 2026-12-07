#include <iostream>

typedef double price_t;

int main() {

    std::string productName;
    int productQuantity;
    price_t price;

    bool running = true;

    while (running) {
        std::cout << "Input the product's name: ";
        std::cin >> productName;

        std::cout << "Input the product's price: ";
        std::cin >> price;

        std::cout << "Input the product's quantity: ";
        std::cin >> productQuantity;

        double subtotal = price * productQuantity;

        double discount = 0.0;
        if (subtotal >= 500000) {
            discount = subtotal * 0.1;
        }
        else if (subtotal >= 250000) {
            discount = subtotal * 0.07;
        }
        else if (subtotal >= 50000) {
            discount = subtotal * 0.05;
        }
        else {
            discount = subtotal * 0.0;
        }
        
        double total = subtotal - discount;

        std::cout << "--- RECEIPT ---" << std::endl;
        std::cout << "Product: " << productName << std::endl;
        std::cout << "Price: " << price << std::endl;
        std::cout << "Quantity: " << productQuantity << std::endl;
        std::cout << "Subtotal: " << subtotal << std:: endl;
        std::cout << "Discount: " << discount << std::endl;
        std::cout << "Total: " << total << std::endl;

        char option;

        do {
            std::cout << "Do you want to buy another products? (y/n)." << std::endl;
            std::cin >> option;

            if (option != 'y' && option != 'n') {
                std::cout << "Please input the valid option. \n *Type the option in lower case!" << std::endl;
            }
        } while (option != 'y' && option != 'n'); {
            if (option == 'y') {
                std::cout << "Okay.";
            }

            else if (option == 'n') {
                std:: cout << "Bye.";
                running = false;
            }
        }
        

       
    }

    return 0;
}