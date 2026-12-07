//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4profiling_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if !(!QT_CONFIG(qml_debug))
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4profiling_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QV4::Profiling::FunctionLocation::FunctionLocation(const QString &name,
//      const QString &file, int line, int column)
extern "C" Q_DECL_EXPORT
QV4::Profiling::FunctionLocation *ritual_ZN3QV49Profiling16FunctionLocationC1ERK7QStringS4_ii(
    const QString *name,
    const QString *file,
    int line,
    int column) {
  return new QV4::Profiling::FunctionLocation(*name, *file, line, column);
}

//  bool QV4::Profiling::FunctionLocation::isValid()
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV49Profiling16FunctionLocation7isValidEv(
    QV4::Profiling::FunctionLocation *self) {
  return self->isValid();
}

//  QV4::Profiling::FunctionLocation::~FunctionLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49Profiling16FunctionLocationD1Ev(
    QV4::Profiling::FunctionLocation *self) {
  delete self;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(!QT_CONFIG(qml_debug))

//  QV4::Profiling::FunctionLocation::FunctionLocation(const
//      QV4::Profiling::FunctionLocation &other)
extern "C" Q_DECL_EXPORT
QV4::Profiling::FunctionLocation *ritual_ZN3QV49Profiling16FunctionLocationC1ERKS1_(
    const QV4::Profiling::FunctionLocation *other) {
  return new QV4::Profiling::FunctionLocation(*other);
}

//  reads the data member QString QV4::Profiling::FunctionLocation::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV49Profiling16FunctionLocation4name(
    QV4::Profiling::FunctionLocation *self) {
  return new QString(self->name);
}

//  writes the data member QString QV4::Profiling::FunctionLocation::name
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling16FunctionLocation4name(
    QV4::Profiling::FunctionLocation *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QV4::Profiling::FunctionLocation::file
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV49Profiling16FunctionLocation4file(
    QV4::Profiling::FunctionLocation *self) {
  return new QString(self->file);
}

//  writes the data member QString QV4::Profiling::FunctionLocation::file
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling16FunctionLocation4file(
    QV4::Profiling::FunctionLocation *self,
    const QString *value) {
  self->file = *value;
}

//  reads the data member int QV4::Profiling::FunctionLocation::line
extern "C" Q_DECL_EXPORT
int ritual_get_3QV49Profiling16FunctionLocation4line(
    QV4::Profiling::FunctionLocation *self) {
  return self->line;
}

//  writes the data member int QV4::Profiling::FunctionLocation::line
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling16FunctionLocation4line(
    QV4::Profiling::FunctionLocation *self,
    int value) {
  self->line = value;
}

//  reads the data member int QV4::Profiling::FunctionLocation::column
extern "C" Q_DECL_EXPORT
int ritual_get_3QV49Profiling16FunctionLocation6column(
    QV4::Profiling::FunctionLocation *self) {
  return self->column;
}

//  writes the data member int QV4::Profiling::FunctionLocation::column
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49Profiling16FunctionLocation6column(
    QV4::Profiling::FunctionLocation *self,
    int value) {
  self->column = value;
}

#endif  // !(!QT_CONFIG(qml_debug))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(!QT_CONFIG(qml_debug))

//  the QMetaType of QV4::Profiling::FunctionLocation, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Profiling_FunctionLocation() {
  return new QMetaType(QMetaType::fromType<QV4::Profiling::FunctionLocation>());
}

#endif  // !(!QT_CONFIG(qml_debug))
