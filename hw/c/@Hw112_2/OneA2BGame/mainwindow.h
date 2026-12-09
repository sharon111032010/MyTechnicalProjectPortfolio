#ifndef MAINWINDOW_H
#define MAINWINDOW_H

#include <QMainWindow>

QT_BEGIN_NAMESPACE
namespace Ui { class MainWindow; }
QT_END_NAMESPACE

class MainWindow : public QMainWindow
{
    Q_OBJECT

public:
    MainWindow(QWidget *parent = nullptr);
    ~MainWindow();

private slots:
    void on_guessButton_clicked();

private:
    Ui::MainWindow *ui;
    QString generateSecretNumber();
    QString secretNumber;
    QString calculateResult(const QString& guess);
};

#endif // MAINWINDOW_H

