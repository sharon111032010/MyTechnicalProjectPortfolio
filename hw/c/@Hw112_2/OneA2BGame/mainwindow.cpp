#include "mainwindow.h"
#include "ui_mainwindow.h"
#include <QTime>
#include <QString>
#include <QMessageBox>

MainWindow::MainWindow(QWidget *parent)
    : QMainWindow(parent)
    , ui(new Ui::MainWindow)
{
    ui->setupUi(this);
    qsrand(QTime(0,0,0).secsTo(QTime::currentTime()));
    secretNumber = generateSecretNumber();
}

MainWindow::~MainWindow()
{
    delete ui;
}

QString MainWindow::generateSecretNumber()
{
    QString num;
    while (num.length() < 4) {
        QString digit = QString::number(qrand() % 10);
        if (!num.contains(digit)) {
            num.append(digit);
        }
    }
    return num;
}

QString MainWindow::calculateResult(const QString &guess)
{
    int a = 0, b = 0;
    for (int i = 0; i < 4; ++i) {
        if (guess[i] == secretNumber[i]) {
            a++;
        } else if (secretNumber.contains(guess[i])) {
            b++;
        }
    }
    return QString("%1A%2B").arg(a).arg(b);
}

void MainWindow::on_guessButton_clicked()
{
    QString guess = ui->guessInput->text();
    if (guess.length() != 4 || guess.contains(QRegExp("[^0-9]"))) {
        QMessageBox::warning(this, "Invalid Input", "Please enter a 4-digit number.");
        return;
    }
    QString result = calculateResult(guess);
    ui->resultLabel->setText(result);
    if (result == "4A0B") {
        QMessageBox::information(this, "Congratulations", "You guessed the correct number!");
        secretNumber = generateSecretNumber();
        ui->resultLabel->setText("");
        ui->guessInput->clear();
    }
}

