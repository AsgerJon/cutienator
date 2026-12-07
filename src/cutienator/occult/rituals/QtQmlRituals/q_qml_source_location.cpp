//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlglobal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlglobal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QQmlSourceLocation::QQmlSourceLocation()
extern "C" Q_DECL_EXPORT
QQmlSourceLocation *ritual_ZN18QQmlSourceLocationC1Ev() {
  return new QQmlSourceLocation();
}

//  QQmlSourceLocation::QQmlSourceLocation(const QString &sourceFile, quint16
//      line, quint16 column)
extern "C" Q_DECL_EXPORT
QQmlSourceLocation *ritual_ZN18QQmlSourceLocationC1ERK7QStringtt(
    const QString *sourceFile,
    quint16 line,
    quint16 column) {
  return new QQmlSourceLocation(*sourceFile, line, column);
}

//  QQmlSourceLocation::~QQmlSourceLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlSourceLocationD1Ev(QQmlSourceLocation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlSourceLocation::QQmlSourceLocation(const QQmlSourceLocation &other)
extern "C" Q_DECL_EXPORT
QQmlSourceLocation *ritual_ZN18QQmlSourceLocationC1ERKS_(
    const QQmlSourceLocation *other) {
  return new QQmlSourceLocation(*other);
}

//  reads the data member QString QQmlSourceLocation::sourceFile
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlSourceLocation10sourceFile(
    QQmlSourceLocation *self) {
  return new QString(self->sourceFile);
}

//  writes the data member QString QQmlSourceLocation::sourceFile
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlSourceLocation10sourceFile(
    QQmlSourceLocation *self,
    const QString *value) {
  self->sourceFile = *value;
}

//  reads the data member quint16 QQmlSourceLocation::line
extern "C" Q_DECL_EXPORT
quint16 ritual_get_18QQmlSourceLocation4line(QQmlSourceLocation *self) {
  return self->line;
}

//  writes the data member quint16 QQmlSourceLocation::line
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlSourceLocation4line(
    QQmlSourceLocation *self,
    quint16 value) {
  self->line = value;
}

//  reads the data member quint16 QQmlSourceLocation::column
extern "C" Q_DECL_EXPORT
quint16 ritual_get_18QQmlSourceLocation6column(QQmlSourceLocation *self) {
  return self->column;
}

//  writes the data member quint16 QQmlSourceLocation::column
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlSourceLocation6column(
    QQmlSourceLocation *self,
    quint16 value) {
  self->column = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlSourceLocation, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSourceLocation() {
  return new QMetaType(QMetaType::fromType<QQmlSourceLocation>());
}
