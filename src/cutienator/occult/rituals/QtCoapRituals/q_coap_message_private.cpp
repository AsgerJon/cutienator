//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapmessage_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#include <QtCore/QList>
#include <QtCoap/QCoapOption>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcoap/src/coap/qcoapmessage.cpp, line 22, as _ZN19QCoapMessagePrivateD2Ev
inline QCoapMessagePrivate::~QCoapMessagePrivate()
{
}

//  from ../qtcoap/src/coap/qcoapmessage.cpp, line 26, as _ZNK19QCoapMessagePrivate5cloneEv
inline QCoapMessagePrivate *QCoapMessagePrivate::clone() const
{
    return new QCoapMessagePrivate(*this);
}

//  from ../qtcoap/src/coap/qcoapmessage.cpp, line 10, as _ZN19QCoapMessagePrivateC1EN12QCoapMessage4TypeE
inline QCoapMessagePrivate::QCoapMessagePrivate(QCoapMessage::Type _type) :
    type(_type)
{
}

//  from ../qtcoap/src/coap/qcoapmessage.cpp, line 260, as _ZNK19QCoapMessagePrivate10findOptionEN11QCoapOption10OptionNameE
inline QList<QCoapOption>::const_iterator
QCoapMessagePrivate::findOption(QCoapOption::OptionName name) const
{
    return std::find_if(options.begin(), options.end(), [name](const QCoapOption &option) {
        return option.name() == name;
    });
}

//  from ../qtcoap/src/coap/qcoapmessage.cpp, line 15, as _ZN19QCoapMessagePrivateC1ERKS_
inline QCoapMessagePrivate::QCoapMessagePrivate(const QCoapMessagePrivate &other) :
    QSharedData(other),
    version(other.version), type(other.type), messageId(other.messageId),
    token(other.token), options(other.options), payload(other.payload)
{
}
//  -----------------------------------------------------------------------

//  A QCoapMessagePrivate that Python can take functions over in. Every QCoapMessagePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQCoapMessagePrivateCall0)(const void *, int *);
class CuteQCoapMessagePrivate : public QCoapMessagePrivate {
public:
  using QCoapMessagePrivate::QCoapMessagePrivate;
  CuteQCoapMessagePrivate(const QCoapMessagePrivate & other) : QCoapMessagePrivate(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QCoapMessagePrivate5cloneEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QCoapMessagePrivate *QCoapMessagePrivate::clone() const
  QCoapMessagePrivate *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQCoapMessagePrivateCall0 call = reinterpret_cast<CuteQCoapMessagePrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QCoapMessagePrivate *>(given);
    }
    return QCoapMessagePrivate::clone();
  }
};

//  QCoapMessagePrivate::QCoapMessagePrivate(QCoapMessage::Type type)
extern "C" Q_DECL_EXPORT
QCoapMessagePrivate *ritual_ZN19QCoapMessagePrivateC1EN12QCoapMessage4TypeE(
    QCoapMessage::Type type) {
  return new CuteQCoapMessagePrivate(type);
}

//  QCoapMessagePrivate::~QCoapMessagePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCoapMessagePrivateD1Ev(QCoapMessagePrivate *self) {
  delete self;
}

//  QCoapMessagePrivate *QCoapMessagePrivate::clone() const
extern "C" Q_DECL_EXPORT
QCoapMessagePrivate *ritual_ZNK19QCoapMessagePrivate5cloneEv(
    const QCoapMessagePrivate *self) {
  return self->clone();
}

//  QList<QCoapOption>::const_iterator
//      QCoapMessagePrivate::findOption(QCoapOption::OptionName name) const
extern "C" Q_DECL_EXPORT
QList<QCoapOption>::const_iterator *ritual_ZNK19QCoapMessagePrivate10findOptionEN11QCoapOption10OptionNameE(
    const QCoapMessagePrivate *self,
    QCoapOption::OptionName name) {
  return new QList<QCoapOption>::const_iterator(self->findOption(name));
}

//  QCoapMessagePrivate::QCoapMessagePrivate(const QCoapMessagePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QCoapMessagePrivate *ritual_ZN19QCoapMessagePrivateC1ERKS_(
    const QCoapMessagePrivate *other) {
  return new CuteQCoapMessagePrivate(*other);
}

//  a Python function taken by a CuteQCoapMessagePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCoapMessagePrivate(
    QCoapMessagePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCoapMessagePrivate *>(self)->take(key, call);
}

//  QCoapMessagePrivate *QCoapMessagePrivate::clone() const
extern "C" Q_DECL_EXPORT
QCoapMessagePrivate *ritual_own_ZNK19QCoapMessagePrivate5cloneEv(
    const QCoapMessagePrivate *self) {
  return self->QCoapMessagePrivate::clone();
}

//  a QList<QCoapOption>::const_iterator a ritual of QCoapMessagePrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QCoapMessagePrivate__QList_QCoapOption_const_iterator(
    QList<QCoapOption>::const_iterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCoap/qcoapoption.h>

//  reads the data member quint8 QCoapMessagePrivate::version
extern "C" Q_DECL_EXPORT
quint8 ritual_get_19QCoapMessagePrivate7version(QCoapMessagePrivate *self) {
  return self->version;
}

//  writes the data member quint8 QCoapMessagePrivate::version
extern "C" Q_DECL_EXPORT
void ritual_set_19QCoapMessagePrivate7version(
    QCoapMessagePrivate *self,
    quint8 value) {
  self->version = value;
}

//  reads the data member QCoapMessage::Type QCoapMessagePrivate::type
extern "C" Q_DECL_EXPORT
QCoapMessage::Type ritual_get_19QCoapMessagePrivate4type(
    QCoapMessagePrivate *self) {
  return self->type;
}

//  writes the data member QCoapMessage::Type QCoapMessagePrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_19QCoapMessagePrivate4type(
    QCoapMessagePrivate *self,
    QCoapMessage::Type value) {
  self->type = value;
}

//  reads the data member quint16 QCoapMessagePrivate::messageId
extern "C" Q_DECL_EXPORT
quint16 ritual_get_19QCoapMessagePrivate9messageId(
    QCoapMessagePrivate *self) {
  return self->messageId;
}

//  writes the data member quint16 QCoapMessagePrivate::messageId
extern "C" Q_DECL_EXPORT
void ritual_set_19QCoapMessagePrivate9messageId(
    QCoapMessagePrivate *self,
    quint16 value) {
  self->messageId = value;
}

//  reads the data member QByteArray QCoapMessagePrivate::token
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QCoapMessagePrivate5token(
    QCoapMessagePrivate *self) {
  return &self->token;
}

//  writes the data member QByteArray QCoapMessagePrivate::token
extern "C" Q_DECL_EXPORT
void ritual_set_19QCoapMessagePrivate5token(
    QCoapMessagePrivate *self,
    const QByteArray *value) {
  self->token = *value;
}

//  reads the data member QList<QCoapOption> QCoapMessagePrivate::options
extern "C" Q_DECL_EXPORT
QList<QCoapOption> *ritual_get_19QCoapMessagePrivate7options(
    QCoapMessagePrivate *self) {
  return &self->options;
}

//  writes the data member QList<QCoapOption> QCoapMessagePrivate::options
extern "C" Q_DECL_EXPORT
void ritual_set_19QCoapMessagePrivate7options(
    QCoapMessagePrivate *self,
    const QList<QCoapOption> *value) {
  self->options = *value;
}

//  reads the data member QByteArray QCoapMessagePrivate::payload
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QCoapMessagePrivate7payload(
    QCoapMessagePrivate *self) {
  return &self->payload;
}

//  writes the data member QByteArray QCoapMessagePrivate::payload
extern "C" Q_DECL_EXPORT
void ritual_set_19QCoapMessagePrivate7payload(
    QCoapMessagePrivate *self,
    const QByteArray *value) {
  self->payload = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCoapMessagePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoapMessagePrivate() {
  return new QMetaType(QMetaType::fromType<QCoapMessagePrivate>());
}
