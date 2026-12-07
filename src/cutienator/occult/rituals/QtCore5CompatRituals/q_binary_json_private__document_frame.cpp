//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qbinaryjson_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QBinaryJsonPrivate::DocumentFrame::DocumentFrame(const Base *b, QString
//      k)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::DocumentFrame *ritual_ZN18QBinaryJsonPrivate13DocumentFrameC1EPKNS_4BaseE7QString(
    const QBinaryJsonPrivate::Base *b,
    const QString *k) {
  return new QBinaryJsonPrivate::DocumentFrame(b, *k);
}

//  QBinaryJsonPrivate::DocumentFrame::~DocumentFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate13DocumentFrameD1Ev(
    QBinaryJsonPrivate::DocumentFrame *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qjsonobject.h>
#include <QtCore/qjsonarray.h>

//  QBinaryJsonPrivate::DocumentFrame::DocumentFrame(const
//      QBinaryJsonPrivate::DocumentFrame &other)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::DocumentFrame *ritual_ZN18QBinaryJsonPrivate13DocumentFrameC1ERKS0_(
    const QBinaryJsonPrivate::DocumentFrame *other) {
  return new QBinaryJsonPrivate::DocumentFrame(*other);
}

//  reads the data member const Base *
//      QBinaryJsonPrivate::DocumentFrame::base
extern "C" Q_DECL_EXPORT
const QBinaryJsonPrivate::Base *ritual_get_18QBinaryJsonPrivate13DocumentFrame4base(
    QBinaryJsonPrivate::DocumentFrame *self) {
  return self->base;
}

//  writes the data member const Base *
//      QBinaryJsonPrivate::DocumentFrame::base
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate13DocumentFrame4base(
    QBinaryJsonPrivate::DocumentFrame *self,
    const QBinaryJsonPrivate::Base *value) {
  self->base = value;
}

//  reads the data member QString QBinaryJsonPrivate::DocumentFrame::key
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QBinaryJsonPrivate13DocumentFrame3key(
    QBinaryJsonPrivate::DocumentFrame *self) {
  return new QString(self->key);
}

//  writes the data member QString QBinaryJsonPrivate::DocumentFrame::key
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate13DocumentFrame3key(
    QBinaryJsonPrivate::DocumentFrame *self,
    const QString *value) {
  self->key = *value;
}

//  reads the data member QJsonObject
//      QBinaryJsonPrivate::DocumentFrame::object
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_get_18QBinaryJsonPrivate13DocumentFrame6object(
    QBinaryJsonPrivate::DocumentFrame *self) {
  return &self->object;
}

//  writes the data member QJsonObject
//      QBinaryJsonPrivate::DocumentFrame::object
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate13DocumentFrame6object(
    QBinaryJsonPrivate::DocumentFrame *self,
    const QJsonObject *value) {
  self->object = *value;
}

//  reads the data member QJsonArray QBinaryJsonPrivate::DocumentFrame::array
extern "C" Q_DECL_EXPORT
QJsonArray *ritual_get_18QBinaryJsonPrivate13DocumentFrame5array(
    QBinaryJsonPrivate::DocumentFrame *self) {
  return &self->array;
}

//  writes the data member QJsonArray
//      QBinaryJsonPrivate::DocumentFrame::array
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate13DocumentFrame5array(
    QBinaryJsonPrivate::DocumentFrame *self,
    const QJsonArray *value) {
  self->array = *value;
}

//  reads the data member uint QBinaryJsonPrivate::DocumentFrame::index
extern "C" Q_DECL_EXPORT
uint ritual_get_18QBinaryJsonPrivate13DocumentFrame5index(
    QBinaryJsonPrivate::DocumentFrame *self) {
  return self->index;
}

//  writes the data member uint QBinaryJsonPrivate::DocumentFrame::index
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate13DocumentFrame5index(
    QBinaryJsonPrivate::DocumentFrame *self,
    uint value) {
  self->index = value;
}

//  reads the data member bool QBinaryJsonPrivate::DocumentFrame::isObject
extern "C" Q_DECL_EXPORT
bool ritual_get_18QBinaryJsonPrivate13DocumentFrame8isObject(
    QBinaryJsonPrivate::DocumentFrame *self) {
  return self->isObject;
}

//  writes the data member bool QBinaryJsonPrivate::DocumentFrame::isObject
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate13DocumentFrame8isObject(
    QBinaryJsonPrivate::DocumentFrame *self,
    bool value) {
  self->isObject = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBinaryJsonPrivate::DocumentFrame, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBinaryJsonPrivate_DocumentFrame() {
  return new QMetaType(QMetaType::fromType<QBinaryJsonPrivate::DocumentFrame>());
}
