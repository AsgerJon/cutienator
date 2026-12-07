//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::Raise::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent5Raise4kindEv() {
  return QScxmlExecutableContent::Raise::kind();
}

//  int QScxmlExecutableContent::Raise::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent5Raise4sizeEv(
    const QScxmlExecutableContent::Raise *self) {
  return self->size();
}

//  QScxmlExecutableContent::Raise::~Raise()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent5RaiseD1Ev(
    QScxmlExecutableContent::Raise *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::Raise::Raise()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Raise *ritual_ZN23QScxmlExecutableContent5RaiseC1Ev() {
  return new QScxmlExecutableContent::Raise();
}

//  QScxmlExecutableContent::Raise::Raise(const
//      QScxmlExecutableContent::Raise &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Raise *ritual_ZN23QScxmlExecutableContent5RaiseC1ERKS0_(
    const QScxmlExecutableContent::Raise *other) {
  return new QScxmlExecutableContent::Raise(*other);
}

//  reads the data member StringId QScxmlExecutableContent::Raise::event
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent5Raise5event(
    QScxmlExecutableContent::Raise *self) {
  return self->event;
}

//  writes the data member StringId QScxmlExecutableContent::Raise::event
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent5Raise5event(
    QScxmlExecutableContent::Raise *self,
    QScxmlExecutableContent::StringId value) {
  self->event = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::Raise, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_Raise() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::Raise>());
}
