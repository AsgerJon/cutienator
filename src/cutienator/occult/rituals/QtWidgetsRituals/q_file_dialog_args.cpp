//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qfiledialog_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qfiledialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFileDialogArgs::~QFileDialogArgs()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QFileDialogArgsD1Ev(QFileDialogArgs *self) {
  delete self;
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>

//  QFileDialogArgs::QFileDialogArgs(const QFileDialogArgs &other)
extern "C" Q_DECL_EXPORT
QFileDialogArgs *ritual_ZN15QFileDialogArgsC1ERKS_(
    const QFileDialogArgs *other) {
  return new QFileDialogArgs(*other);
}

//  reads the data member QWidget * QFileDialogArgs::parent
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_15QFileDialogArgs6parent(QFileDialogArgs *self) {
  return self->parent;
}

//  writes the data member QWidget * QFileDialogArgs::parent
extern "C" Q_DECL_EXPORT
void ritual_set_15QFileDialogArgs6parent(
    QFileDialogArgs *self,
    QWidget *value) {
  self->parent = value;
}

//  reads the data member QString QFileDialogArgs::caption
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QFileDialogArgs7caption(QFileDialogArgs *self) {
  return new QString(self->caption);
}

//  writes the data member QString QFileDialogArgs::caption
extern "C" Q_DECL_EXPORT
void ritual_set_15QFileDialogArgs7caption(
    QFileDialogArgs *self,
    const QString *value) {
  self->caption = *value;
}

//  reads the data member QUrl QFileDialogArgs::directory
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_15QFileDialogArgs9directory(QFileDialogArgs *self) {
  return &self->directory;
}

//  writes the data member QUrl QFileDialogArgs::directory
extern "C" Q_DECL_EXPORT
void ritual_set_15QFileDialogArgs9directory(
    QFileDialogArgs *self,
    const QUrl *value) {
  self->directory = *value;
}

//  reads the data member QString QFileDialogArgs::selection
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QFileDialogArgs9selection(QFileDialogArgs *self) {
  return new QString(self->selection);
}

//  writes the data member QString QFileDialogArgs::selection
extern "C" Q_DECL_EXPORT
void ritual_set_15QFileDialogArgs9selection(
    QFileDialogArgs *self,
    const QString *value) {
  self->selection = *value;
}

//  reads the data member QString QFileDialogArgs::filter
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QFileDialogArgs6filter(QFileDialogArgs *self) {
  return new QString(self->filter);
}

//  writes the data member QString QFileDialogArgs::filter
extern "C" Q_DECL_EXPORT
void ritual_set_15QFileDialogArgs6filter(
    QFileDialogArgs *self,
    const QString *value) {
  self->filter = *value;
}

//  reads the data member QFileDialog::FileMode QFileDialogArgs::mode
extern "C" Q_DECL_EXPORT
QFileDialog::FileMode ritual_get_15QFileDialogArgs4mode(
    QFileDialogArgs *self) {
  return self->mode;
}

//  writes the data member QFileDialog::FileMode QFileDialogArgs::mode
extern "C" Q_DECL_EXPORT
void ritual_set_15QFileDialogArgs4mode(
    QFileDialogArgs *self,
    QFileDialog::FileMode value) {
  self->mode = value;
}

//  reads the data member QFileDialog::Options QFileDialogArgs::options
extern "C" Q_DECL_EXPORT
int ritual_get_15QFileDialogArgs7options(QFileDialogArgs *self) {
  return static_cast<int>(self->options.toInt());
}

//  writes the data member QFileDialog::Options QFileDialogArgs::options
extern "C" Q_DECL_EXPORT
void ritual_set_15QFileDialogArgs7options(QFileDialogArgs *self, int value) {
  self->options = QFlags<QFileDialog::Option>::fromInt(value);
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)
