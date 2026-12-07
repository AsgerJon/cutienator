//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextinput_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextinput_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qchar.h>

//  QQuickTextInputPrivate::Command::Command()
extern "C" Q_DECL_EXPORT
QQuickTextInputPrivate::Command *ritual_ZN22QQuickTextInputPrivate7CommandC1Ev() {
  return new QQuickTextInputPrivate::Command();
}

//  QQuickTextInputPrivate::Command::Command(CommandType t, int p, QChar c,
//      int ss, int se)
extern "C" Q_DECL_EXPORT
QQuickTextInputPrivate::Command *ritual_ZN22QQuickTextInputPrivate7CommandC1ENS_11CommandTypeEi5QCharii(
    QQuickTextInputPrivate::CommandType t,
    int p,
    const QChar *c,
    int ss,
    int se) {
  return new QQuickTextInputPrivate::Command(t, p, *c, ss, se);
}

//  QQuickTextInputPrivate::Command::~Command()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTextInputPrivate7CommandD1Ev(
    QQuickTextInputPrivate::Command *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQuickTextInputPrivate::Command::Command(const
//      QQuickTextInputPrivate::Command &other)
extern "C" Q_DECL_EXPORT
QQuickTextInputPrivate::Command *ritual_ZN22QQuickTextInputPrivate7CommandC1ERKS0_(
    const QQuickTextInputPrivate::Command *other) {
  return new QQuickTextInputPrivate::Command(*other);
}

//  reads the data member uint QQuickTextInputPrivate::Command::type
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickTextInputPrivate7Command4type(
    QQuickTextInputPrivate::Command *self) {
  return self->type;
}

//  writes the data member uint QQuickTextInputPrivate::Command::type
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate7Command4type(
    QQuickTextInputPrivate::Command *self,
    uint value) {
  self->type = value;
}

//  reads the data member QChar QQuickTextInputPrivate::Command::uc
extern "C" Q_DECL_EXPORT
QChar *ritual_get_22QQuickTextInputPrivate7Command2uc(
    QQuickTextInputPrivate::Command *self) {
  return &self->uc;
}

//  writes the data member QChar QQuickTextInputPrivate::Command::uc
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate7Command2uc(
    QQuickTextInputPrivate::Command *self,
    const QChar *value) {
  self->uc = *value;
}

//  reads the data member int QQuickTextInputPrivate::Command::pos
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTextInputPrivate7Command3pos(
    QQuickTextInputPrivate::Command *self) {
  return self->pos;
}

//  writes the data member int QQuickTextInputPrivate::Command::pos
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate7Command3pos(
    QQuickTextInputPrivate::Command *self,
    int value) {
  self->pos = value;
}

//  reads the data member int QQuickTextInputPrivate::Command::selStart
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTextInputPrivate7Command8selStart(
    QQuickTextInputPrivate::Command *self) {
  return self->selStart;
}

//  writes the data member int QQuickTextInputPrivate::Command::selStart
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate7Command8selStart(
    QQuickTextInputPrivate::Command *self,
    int value) {
  self->selStart = value;
}

//  reads the data member int QQuickTextInputPrivate::Command::selEnd
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTextInputPrivate7Command6selEnd(
    QQuickTextInputPrivate::Command *self) {
  return self->selEnd;
}

//  writes the data member int QQuickTextInputPrivate::Command::selEnd
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTextInputPrivate7Command6selEnd(
    QQuickTextInputPrivate::Command *self,
    int value) {
  self->selEnd = value;
}

//  QList<QQuickTextInputPrivate::Command>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickTextInputPrivate::Command> *ritual_list_make_QQuickTextInputPrivate__Command() {
  return new QList<QQuickTextInputPrivate::Command>();
}

//  void QList<QQuickTextInputPrivate::Command>::append(const
//      QQuickTextInputPrivate::Command &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickTextInputPrivate__Command(
    QList<QQuickTextInputPrivate::Command> *self,
    const QQuickTextInputPrivate::Command *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickTextInputPrivate::Command>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickTextInputPrivate__Command(
    const QList<QQuickTextInputPrivate::Command> *self) {
  return self->size();
}

//  const QQuickTextInputPrivate::Command
//      &QList<QQuickTextInputPrivate::Command>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickTextInputPrivate::Command *ritual_list_at_QQuickTextInputPrivate__Command(
    const QList<QQuickTextInputPrivate::Command> *self,
    long long index) {
  return new QQuickTextInputPrivate::Command(self->at(index));
}

//  QList<QQuickTextInputPrivate::Command>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickTextInputPrivate__Command(
    QList<QQuickTextInputPrivate::Command> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextInputPrivate::Command, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextInputPrivate_Command() {
  return new QMetaType(QMetaType::fromType<QQuickTextInputPrivate::Command>());
}

//  the QMetaType of QList<QQuickTextInputPrivate::Command>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickTextInputPrivate__Command() {
  return new QMetaType(QMetaType::fromType<QList<QQuickTextInputPrivate::Command>>());
}

//  the QMetaSequence of QList<QQuickTextInputPrivate::Command>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickTextInputPrivate__Command() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickTextInputPrivate::Command>>());
}
