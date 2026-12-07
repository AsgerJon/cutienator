//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslogger_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljslogger_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  quint32 Message::lineForDisabling() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK7Message16lineForDisablingEv(const Message *self) {
  return self->lineForDisabling();
}

//  Message::~Message()
extern "C" Q_DECL_EXPORT
void ritual_ZN7MessageD1Ev(Message *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Message::Message()
extern "C" Q_DECL_EXPORT
Message *ritual_ZN7MessageC1Ev() {
  return new Message();
}

//  Message::Message(const Message &other)
extern "C" Q_DECL_EXPORT
Message *ritual_ZN7MessageC1ERKS_(const Message *other) {
  return new Message(*other);
}

//  reads the data member QAnyStringView Message::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_7Message2id(Message *self) {
  return new QString(self->id.toString());
}

//  writes the data member QAnyStringView Message::id
extern "C" Q_DECL_EXPORT
void ritual_set_7Message2id(Message *self, const QString *value) {
  self->id = QAnyStringView(*value);
}

//  reads the data member CompilationStatus Message::compilationStatus
extern "C" Q_DECL_EXPORT
Message::CompilationStatus ritual_get_7Message17compilationStatus(
    Message *self) {
  return self->compilationStatus;
}

//  writes the data member CompilationStatus Message::compilationStatus
extern "C" Q_DECL_EXPORT
void ritual_set_7Message17compilationStatus(
    Message *self,
    Message::CompilationStatus value) {
  self->compilationStatus = value;
}

//  QList<Message>::QList()
extern "C" Q_DECL_EXPORT
QList<Message> *ritual_list_make_Message() {
  return new QList<Message>();
}

//  void QList<Message>::append(const Message &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Message(QList<Message> *self, const Message *element) {
  self->append(*element);
}

//  qsizetype QList<Message>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Message(const QList<Message> *self) {
  return self->size();
}

//  const Message &QList<Message>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Message *ritual_list_at_Message(
    const QList<Message> *self,
    long long index) {
  return new Message(self->at(index));
}

//  QList<Message>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Message(QList<Message> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member std::optional<QQmlJSFixSuggestion>
//      Message::fixSuggestion
extern "C" Q_DECL_EXPORT
QQmlJSFixSuggestion *ritual_get_7Message13fixSuggestion(Message *self) {
  return [](std::optional<QQmlJSFixSuggestion> given) -> QQmlJSFixSuggestion * {
    return given ? new QQmlJSFixSuggestion(std::move(*given)) : nullptr;
  }(self->fixSuggestion);
}

//  writes the data member std::optional<QQmlJSFixSuggestion>
//      Message::fixSuggestion
extern "C" Q_DECL_EXPORT
void ritual_set_7Message13fixSuggestion(
    Message *self,
    const QQmlJSFixSuggestion *value) {
  self->fixSuggestion = value ? std::optional<QQmlJSFixSuggestion>(*value) : std::optional<QQmlJSFixSuggestion>();
}

//  reads the data member std::optional<quint32>
//      Message::customLineForDisabling
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_get_7Message22customLineForDisabling(
    Message *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<quint32> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(self->customLineForDisabling);
}

//  writes the data member std::optional<quint32>
//      Message::customLineForDisabling
extern "C" Q_DECL_EXPORT
void ritual_set_7Message22customLineForDisabling(
    Message *self,
    const unsigned long long *value) {
  self->customLineForDisabling = value ? std::optional<quint32>(static_cast<quint32>(*value)) : std::optional<quint32>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Message, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Message() {
  return new QMetaType(QMetaType::fromType<Message>());
}

//  the QMetaType of QList<Message>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Message() {
  return new QMetaType(QMetaType::fromType<QList<Message>>());
}

//  the QMetaSequence of QList<Message>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Message() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Message>>());
}
