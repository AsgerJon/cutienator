//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsdiagnosticmessage_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsdiagnosticmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QQmlJS::DiagnosticMessage::isError() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS17DiagnosticMessage7isErrorEv(
    const QQmlJS::DiagnosticMessage *self) {
  return self->isError();
}

//  bool QQmlJS::DiagnosticMessage::isWarning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS17DiagnosticMessage9isWarningEv(
    const QQmlJS::DiagnosticMessage *self) {
  return self->isWarning();
}

//  QQmlJS::DiagnosticMessage::~DiagnosticMessage()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS17DiagnosticMessageD1Ev(
    QQmlJS::DiagnosticMessage *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQml/private/qqmljssourcelocation_p.h>
#include <QtCore/qlist.h>

//  QQmlJS::DiagnosticMessage::DiagnosticMessage()
extern "C" Q_DECL_EXPORT
QQmlJS::DiagnosticMessage *ritual_ZN6QQmlJS17DiagnosticMessageC1Ev() {
  return new QQmlJS::DiagnosticMessage();
}

//  QQmlJS::DiagnosticMessage::DiagnosticMessage(const
//      QQmlJS::DiagnosticMessage &other)
extern "C" Q_DECL_EXPORT
QQmlJS::DiagnosticMessage *ritual_ZN6QQmlJS17DiagnosticMessageC1ERKS0_(
    const QQmlJS::DiagnosticMessage *other) {
  return new QQmlJS::DiagnosticMessage(*other);
}

//  reads the data member QString QQmlJS::DiagnosticMessage::message
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS17DiagnosticMessage7message(
    QQmlJS::DiagnosticMessage *self) {
  return new QString(self->message);
}

//  writes the data member QString QQmlJS::DiagnosticMessage::message
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS17DiagnosticMessage7message(
    QQmlJS::DiagnosticMessage *self,
    const QString *value) {
  self->message = *value;
}

//  reads the data member QtMsgType QQmlJS::DiagnosticMessage::type
extern "C" Q_DECL_EXPORT
QtMsgType ritual_get_6QQmlJS17DiagnosticMessage4type(
    QQmlJS::DiagnosticMessage *self) {
  return self->type;
}

//  writes the data member QtMsgType QQmlJS::DiagnosticMessage::type
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS17DiagnosticMessage4type(
    QQmlJS::DiagnosticMessage *self,
    QtMsgType value) {
  self->type = value;
}

//  reads the data member SourceLocation QQmlJS::DiagnosticMessage::loc
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS17DiagnosticMessage3loc(
    QQmlJS::DiagnosticMessage *self) {
  return &self->loc;
}

//  writes the data member SourceLocation QQmlJS::DiagnosticMessage::loc
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS17DiagnosticMessage3loc(
    QQmlJS::DiagnosticMessage *self,
    const QQmlJS::SourceLocation *value) {
  self->loc = *value;
}

//  QList<QQmlJS::DiagnosticMessage>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJS::DiagnosticMessage> *ritual_list_make_QQmlJS__DiagnosticMessage() {
  return new QList<QQmlJS::DiagnosticMessage>();
}

//  void QList<QQmlJS::DiagnosticMessage>::append(const
//      QQmlJS::DiagnosticMessage &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJS__DiagnosticMessage(
    QList<QQmlJS::DiagnosticMessage> *self,
    const QQmlJS::DiagnosticMessage *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJS::DiagnosticMessage>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJS__DiagnosticMessage(
    const QList<QQmlJS::DiagnosticMessage> *self) {
  return self->size();
}

//  const QQmlJS::DiagnosticMessage
//      &QList<QQmlJS::DiagnosticMessage>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlJS::DiagnosticMessage *ritual_list_at_QQmlJS__DiagnosticMessage(
    const QList<QQmlJS::DiagnosticMessage> *self,
    long long index) {
  return new QQmlJS::DiagnosticMessage(self->at(index));
}

//  QList<QQmlJS::DiagnosticMessage>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJS__DiagnosticMessage(
    QList<QQmlJS::DiagnosticMessage> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::DiagnosticMessage, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_DiagnosticMessage() {
  return new QMetaType(QMetaType::fromType<QQmlJS::DiagnosticMessage>());
}

//  the QMetaType of QList<QQmlJS::DiagnosticMessage>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJS__DiagnosticMessage() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJS::DiagnosticMessage>>());
}

//  the QMetaSequence of QList<QQmlJS::DiagnosticMessage>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJS__DiagnosticMessage() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJS::DiagnosticMessage>>());
}
