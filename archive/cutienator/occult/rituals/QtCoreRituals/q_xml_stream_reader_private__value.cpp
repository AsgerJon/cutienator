//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qxmlstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QXmlStreamReaderPrivate::Value::~Value()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate5ValueD1Ev(
    QXmlStreamReaderPrivate::Value *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  QXmlStreamReaderPrivate::Value::Value()
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Value *ritual_ZN23QXmlStreamReaderPrivate5ValueC1Ev() {
  return new QXmlStreamReaderPrivate::Value();
}

//  QXmlStreamReaderPrivate::Value::Value(const
//      QXmlStreamReaderPrivate::Value &other)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Value *ritual_ZN23QXmlStreamReaderPrivate5ValueC1ERKS0_(
    const QXmlStreamReaderPrivate::Value *other) {
  return new QXmlStreamReaderPrivate::Value(*other);
}

//  reads the data member qsizetype QXmlStreamReaderPrivate::Value::pos
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_23QXmlStreamReaderPrivate5Value3pos(
    QXmlStreamReaderPrivate::Value *self) {
  return self->pos;
}

//  writes the data member qsizetype QXmlStreamReaderPrivate::Value::pos
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate5Value3pos(
    QXmlStreamReaderPrivate::Value *self,
    qsizetype value) {
  self->pos = value;
}

//  reads the data member qsizetype QXmlStreamReaderPrivate::Value::len
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_23QXmlStreamReaderPrivate5Value3len(
    QXmlStreamReaderPrivate::Value *self) {
  return self->len;
}

//  writes the data member qsizetype QXmlStreamReaderPrivate::Value::len
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate5Value3len(
    QXmlStreamReaderPrivate::Value *self,
    qsizetype value) {
  self->len = value;
}

//  reads the data member qint16 QXmlStreamReaderPrivate::Value::prefix
extern "C" Q_DECL_EXPORT
qint16 ritual_get_23QXmlStreamReaderPrivate5Value6prefix(
    QXmlStreamReaderPrivate::Value *self) {
  return self->prefix;
}

//  writes the data member qint16 QXmlStreamReaderPrivate::Value::prefix
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate5Value6prefix(
    QXmlStreamReaderPrivate::Value *self,
    qint16 value) {
  self->prefix = value;
}

//  reads the data member ushort QXmlStreamReaderPrivate::Value::c
extern "C" Q_DECL_EXPORT
ushort ritual_get_23QXmlStreamReaderPrivate5Value1c(
    QXmlStreamReaderPrivate::Value *self) {
  return self->c;
}

//  writes the data member ushort QXmlStreamReaderPrivate::Value::c
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate5Value1c(
    QXmlStreamReaderPrivate::Value *self,
    ushort value) {
  self->c = value;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  the QMetaType of QXmlStreamReaderPrivate::Value, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamReaderPrivate_Value() {
  return new QMetaType(QMetaType::fromType<QXmlStreamReaderPrivate::Value>());
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
