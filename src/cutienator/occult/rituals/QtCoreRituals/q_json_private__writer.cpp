//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qjsonwriter_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qjsonwriter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QJsonPrivate::Writer::~Writer()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QJsonPrivate6WriterD1Ev(QJsonPrivate::Writer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QJsonPrivate::Writer::Writer()
extern "C" Q_DECL_EXPORT
QJsonPrivate::Writer *ritual_ZN12QJsonPrivate6WriterC1Ev() {
  return new QJsonPrivate::Writer();
}

//  QJsonPrivate::Writer::Writer(const QJsonPrivate::Writer &other)
extern "C" Q_DECL_EXPORT
QJsonPrivate::Writer *ritual_ZN12QJsonPrivate6WriterC1ERKS0_(
    const QJsonPrivate::Writer *other) {
  return new QJsonPrivate::Writer(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJsonPrivate::Writer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJsonPrivate_Writer() {
  return new QMetaType(QMetaType::fromType<QJsonPrivate::Writer>());
}
