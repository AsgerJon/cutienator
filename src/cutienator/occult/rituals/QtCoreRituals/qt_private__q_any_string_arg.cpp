//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstring.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qstring.h>
#include <QtCore/qanystringview.h>

//  QtPrivate::QAnyStringArg::QAnyStringArg()
extern "C" Q_DECL_EXPORT
QtPrivate::QAnyStringArg *ritual_ZN9QtPrivate13QAnyStringArgC1Ev() {
  return new QtPrivate::QAnyStringArg();
}

//  QtPrivate::QAnyStringArg::QAnyStringArg(QAnyStringView v)
extern "C" Q_DECL_EXPORT
QtPrivate::QAnyStringArg *ritual_ZN9QtPrivate13QAnyStringArgC1E14QAnyStringView(
    const QString *v) {
  return new QtPrivate::QAnyStringArg(QAnyStringView(*v));
}

//  QtPrivate::QAnyStringArg::~QAnyStringArg()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate13QAnyStringArgD1Ev(QtPrivate::QAnyStringArg *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QAnyStringArg::QAnyStringArg(const QtPrivate::QAnyStringArg
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QAnyStringArg *ritual_ZN9QtPrivate13QAnyStringArgC1ERKS0_(
    const QtPrivate::QAnyStringArg *other) {
  return new QtPrivate::QAnyStringArg(*other);
}

//  reads the data member QAnyStringView QtPrivate::QAnyStringArg::string
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QtPrivate13QAnyStringArg6string(
    QtPrivate::QAnyStringArg *self) {
  return new QString(self->string.toString());
}

//  writes the data member QAnyStringView QtPrivate::QAnyStringArg::string
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate13QAnyStringArg6string(
    QtPrivate::QAnyStringArg *self,
    const QString *value) {
  self->string = QAnyStringView(*value);
}
