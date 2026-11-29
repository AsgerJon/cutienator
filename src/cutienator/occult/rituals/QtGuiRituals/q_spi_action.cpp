//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSpiAction::~QSpiAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSpiActionD1Ev(QSpiAction *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtCore/qstring.h>

//  QSpiAction::QSpiAction()
extern "C" Q_DECL_EXPORT
QSpiAction *ritual_ZN10QSpiActionC1Ev() {
  return new QSpiAction();
}

//  QSpiAction::QSpiAction(const QSpiAction &other)
extern "C" Q_DECL_EXPORT
QSpiAction *ritual_ZN10QSpiActionC1ERKS_(const QSpiAction *other) {
  return new QSpiAction(*other);
}

//  reads the data member QString QSpiAction::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QSpiAction4name(QSpiAction *self) {
  return new QString(self->name);
}

//  writes the data member QString QSpiAction::name
extern "C" Q_DECL_EXPORT
void ritual_set_10QSpiAction4name(QSpiAction *self, const QString *value) {
  self->name = *value;
}

//  reads the data member QString QSpiAction::description
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QSpiAction11description(QSpiAction *self) {
  return new QString(self->description);
}

//  writes the data member QString QSpiAction::description
extern "C" Q_DECL_EXPORT
void ritual_set_10QSpiAction11description(
    QSpiAction *self,
    const QString *value) {
  self->description = *value;
}

//  reads the data member QString QSpiAction::keyBinding
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QSpiAction10keyBinding(QSpiAction *self) {
  return new QString(self->keyBinding);
}

//  writes the data member QString QSpiAction::keyBinding
extern "C" Q_DECL_EXPORT
void ritual_set_10QSpiAction10keyBinding(
    QSpiAction *self,
    const QString *value) {
  self->keyBinding = *value;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
