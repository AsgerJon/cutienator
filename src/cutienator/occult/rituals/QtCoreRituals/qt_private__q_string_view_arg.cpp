//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstring.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>

//  QtPrivate::QStringViewArg::QStringViewArg()
extern "C" Q_DECL_EXPORT
QtPrivate::QStringViewArg *ritual_ZN9QtPrivate14QStringViewArgC1Ev() {
  return new QtPrivate::QStringViewArg();
}

//  QtPrivate::QStringViewArg::QStringViewArg(QStringView v)
extern "C" Q_DECL_EXPORT
QtPrivate::QStringViewArg *ritual_ZN9QtPrivate14QStringViewArgC1E11QStringView(
    const QString *v) {
  return new QtPrivate::QStringViewArg(QStringView(*v));
}

//  QtPrivate::QStringViewArg::~QStringViewArg()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate14QStringViewArgD1Ev(
    QtPrivate::QStringViewArg *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QStringViewArg::QStringViewArg(const QtPrivate::QStringViewArg
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QStringViewArg *ritual_ZN9QtPrivate14QStringViewArgC1ERKS0_(
    const QtPrivate::QStringViewArg *other) {
  return new QtPrivate::QStringViewArg(*other);
}

//  reads the data member QStringView QtPrivate::QStringViewArg::string
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QtPrivate14QStringViewArg6string(
    QtPrivate::QStringViewArg *self) {
  return new QString(self->string.toString());
}

//  writes the data member QStringView QtPrivate::QStringViewArg::string
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14QStringViewArg6string(
    QtPrivate::QStringViewArg *self,
    const QString *value) {
  self->string = QStringView(*value);
}
