//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const Parameter *QV4::CompiledData::Signal::parameterAt(int idx) const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Parameter *ritual_ZNK3QV412CompiledData6Signal11parameterAtEi(
    const QV4::CompiledData::Signal *self,
    int idx) {
  return self->parameterAt(idx);
}

//  int QV4::CompiledData::Signal::calculateSize(int nParameters)
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV412CompiledData6Signal13calculateSizeEi(int nParameters) {
  return QV4::CompiledData::Signal::calculateSize(nParameters);
}

//  const Parameter *QV4::CompiledData::Signal::parametersBegin() const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Parameter *ritual_ZNK3QV412CompiledData6Signal15parametersBeginEv(
    const QV4::CompiledData::Signal *self) {
  return self->parametersBegin();
}

//  const Parameter *QV4::CompiledData::Signal::parametersEnd() const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Parameter *ritual_ZNK3QV412CompiledData6Signal13parametersEndEv(
    const QV4::CompiledData::Signal *self) {
  return self->parametersEnd();
}

//  int QV4::CompiledData::Signal::parameterCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV412CompiledData6Signal14parameterCountEv(
    const QV4::CompiledData::Signal *self) {
  return self->parameterCount();
}

//  QV4::CompiledData::Signal::~Signal()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData6SignalD1Ev(
    QV4::CompiledData::Signal *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::Signal::Signal()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Signal *ritual_ZN3QV412CompiledData6SignalC1Ev() {
  return new QV4::CompiledData::Signal();
}

//  QV4::CompiledData::Signal::Signal(const QV4::CompiledData::Signal &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Signal *ritual_ZN3QV412CompiledData6SignalC1ERKS1_(
    const QV4::CompiledData::Signal *other) {
  return new QV4::CompiledData::Signal(*other);
}

//  reads the data member Location QV4::CompiledData::Signal::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData6Signal8location(
    QV4::CompiledData::Signal *self) {
  return &self->location;
}

//  writes the data member Location QV4::CompiledData::Signal::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData6Signal8location(
    QV4::CompiledData::Signal *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::Signal, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_Signal() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::Signal>());
}
