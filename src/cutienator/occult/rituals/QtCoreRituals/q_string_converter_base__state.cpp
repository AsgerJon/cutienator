//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstringconverter_base.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qstringconverter.h>
#include <QtCore/qmetatype.h>

//  QStringConverterBase::State::State(Flags f)
extern "C" Q_DECL_EXPORT
QStringConverterBase::State *ritual_ZN20QStringConverterBase5StateC1E6QFlagsINS_4FlagEE(
    int f) {
  return new QStringConverterBase::State(
      QFlags<QStringConverterBase::Flag>::fromInt(f));
}

//  QStringConverterBase::State::~State()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStringConverterBase5StateD1Ev(
    QStringConverterBase::State *self) {
  delete self;
}

//  QStringConverterBase::State::State(State &&other)
extern "C" Q_DECL_EXPORT
QStringConverterBase::State *ritual_ZN20QStringConverterBase5StateC1EOS0_(
    QStringConverterBase::State *other) {
  return new QStringConverterBase::State(std::move(*other));
}

//  State &QStringConverterBase::State::operator=(State &&other)
extern "C" Q_DECL_EXPORT
QStringConverterBase::State *ritual_ZN20QStringConverterBase5StateaSEOS0_(
    QStringConverterBase::State *self,
    QStringConverterBase::State *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QStringConverterBase::State::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStringConverterBase5State5clearEv(
    QStringConverterBase::State *self) {
  self->clear();
}

//  void QStringConverterBase::State::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStringConverterBase5State5resetEv(
    QStringConverterBase::State *self) {
  self->reset();
}

//  reads the data member Flags QStringConverterBase::State::flags
extern "C" Q_DECL_EXPORT
int ritual_get_20QStringConverterBase5State5flags(
    QStringConverterBase::State *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member Flags QStringConverterBase::State::flags
extern "C" Q_DECL_EXPORT
void ritual_set_20QStringConverterBase5State5flags(
    QStringConverterBase::State *self,
    int value) {
  self->flags = QFlags<QStringConverterBase::Flag>::fromInt(value);
}

//  reads the data member int QStringConverterBase::State::internalState
extern "C" Q_DECL_EXPORT
int ritual_get_20QStringConverterBase5State13internalState(
    QStringConverterBase::State *self) {
  return self->internalState;
}

//  writes the data member int QStringConverterBase::State::internalState
extern "C" Q_DECL_EXPORT
void ritual_set_20QStringConverterBase5State13internalState(
    QStringConverterBase::State *self,
    int value) {
  self->internalState = value;
}

//  reads the data member qsizetype
//      QStringConverterBase::State::remainingChars
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QStringConverterBase5State14remainingChars(
    QStringConverterBase::State *self) {
  return self->remainingChars;
}

//  writes the data member qsizetype
//      QStringConverterBase::State::remainingChars
extern "C" Q_DECL_EXPORT
void ritual_set_20QStringConverterBase5State14remainingChars(
    QStringConverterBase::State *self,
    qsizetype value) {
  self->remainingChars = value;
}

//  reads the data member qsizetype QStringConverterBase::State::invalidChars
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QStringConverterBase5State12invalidChars(
    QStringConverterBase::State *self) {
  return self->invalidChars;
}

//  writes the data member qsizetype
//      QStringConverterBase::State::invalidChars
extern "C" Q_DECL_EXPORT
void ritual_set_20QStringConverterBase5State12invalidChars(
    QStringConverterBase::State *self,
    qsizetype value) {
  self->invalidChars = value;
}

//  reads the data member ClearDataFn QStringConverterBase::State::clearFn
extern "C" Q_DECL_EXPORT
void *ritual_get_20QStringConverterBase5State7clearFn(
    QStringConverterBase::State *self) {
  return reinterpret_cast<void *>(self->clearFn);
}

//  writes the data member ClearDataFn QStringConverterBase::State::clearFn
extern "C" Q_DECL_EXPORT
void ritual_set_20QStringConverterBase5State7clearFn(
    QStringConverterBase::State *self,
    void *value) {
  self->clearFn = reinterpret_cast<QStringConverterBase::State::ClearDataFn>(value);
}

//  the QMetaType of QStringConverterBase::State, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStringConverterBase_State() {
  return new QMetaType(QMetaType::fromType<QStringConverterBase::State>());
}
