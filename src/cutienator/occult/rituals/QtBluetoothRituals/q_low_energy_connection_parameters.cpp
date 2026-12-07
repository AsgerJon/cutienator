//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qlowenergyconnectionparameters.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtBluetooth/qlowenergyconnectionparameters.h>

//  QLowEnergyConnectionParameters::QLowEnergyConnectionParameters()
extern "C" Q_DECL_EXPORT
QLowEnergyConnectionParameters *ritual_ZN30QLowEnergyConnectionParametersC1Ev() {
  return new QLowEnergyConnectionParameters();
}

//  QLowEnergyConnectionParameters::QLowEnergyConnectionParameters(const
//      QLowEnergyConnectionParameters &other)
extern "C" Q_DECL_EXPORT
QLowEnergyConnectionParameters *ritual_ZN30QLowEnergyConnectionParametersC1ERKS_(
    const QLowEnergyConnectionParameters *other) {
  return new QLowEnergyConnectionParameters(*other);
}

//  QLowEnergyConnectionParameters::~QLowEnergyConnectionParameters()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QLowEnergyConnectionParametersD1Ev(
    QLowEnergyConnectionParameters *self) {
  delete self;
}

//  QLowEnergyConnectionParameters
//      &QLowEnergyConnectionParameters::operator=(const
//      QLowEnergyConnectionParameters &other)
extern "C" Q_DECL_EXPORT
QLowEnergyConnectionParameters *ritual_ZN30QLowEnergyConnectionParametersaSERKS_(
    QLowEnergyConnectionParameters *self,
    const QLowEnergyConnectionParameters *other) {
  return &(self->operator=(*other));
}

//  bool operator==(const QLowEnergyConnectionParameters &a, const
//      QLowEnergyConnectionParameters &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK30QLowEnergyConnectionParametersS1_(
    const QLowEnergyConnectionParameters *a,
    const QLowEnergyConnectionParameters *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QLowEnergyConnectionParameters &a, const
//      QLowEnergyConnectionParameters &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK30QLowEnergyConnectionParametersS1_(
    const QLowEnergyConnectionParameters *a,
    const QLowEnergyConnectionParameters *b) {
  return operator!=(*a, *b);
}

//  void QLowEnergyConnectionParameters::setIntervalRange(double minimum,
//      double maximum)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QLowEnergyConnectionParameters16setIntervalRangeEdd(
    QLowEnergyConnectionParameters *self,
    double minimum,
    double maximum) {
  self->setIntervalRange(minimum, maximum);
}

//  double QLowEnergyConnectionParameters::minimumInterval() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK30QLowEnergyConnectionParameters15minimumIntervalEv(
    const QLowEnergyConnectionParameters *self) {
  return self->minimumInterval();
}

//  double QLowEnergyConnectionParameters::maximumInterval() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK30QLowEnergyConnectionParameters15maximumIntervalEv(
    const QLowEnergyConnectionParameters *self) {
  return self->maximumInterval();
}

//  void QLowEnergyConnectionParameters::setLatency(int latency)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QLowEnergyConnectionParameters10setLatencyEi(
    QLowEnergyConnectionParameters *self,
    int latency) {
  self->setLatency(latency);
}

//  int QLowEnergyConnectionParameters::latency() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK30QLowEnergyConnectionParameters7latencyEv(
    const QLowEnergyConnectionParameters *self) {
  return self->latency();
}

//  void QLowEnergyConnectionParameters::setSupervisionTimeout(int timeout)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QLowEnergyConnectionParameters21setSupervisionTimeoutEi(
    QLowEnergyConnectionParameters *self,
    int timeout) {
  self->setSupervisionTimeout(timeout);
}

//  int QLowEnergyConnectionParameters::supervisionTimeout() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK30QLowEnergyConnectionParameters18supervisionTimeoutEv(
    const QLowEnergyConnectionParameters *self) {
  return self->supervisionTimeout();
}

//  void QLowEnergyConnectionParameters::swap(QLowEnergyConnectionParameters
//      &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QLowEnergyConnectionParameters4swapERS_(
    QLowEnergyConnectionParameters *self,
    QLowEnergyConnectionParameters *other) {
  self->swap(*other);
}

//  bool QLowEnergyConnectionParameters::equals(const
//      QLowEnergyConnectionParameters &a, const
//      QLowEnergyConnectionParameters &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN30QLowEnergyConnectionParameters6equalsERKS_S1_(
    const QLowEnergyConnectionParameters *a,
    const QLowEnergyConnectionParameters *b) {
  return QLowEnergyConnectionParameters::equals(*a, *b);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLowEnergyConnectionParameters, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLowEnergyConnectionParameters() {
  return new QMetaType(QMetaType::fromType<QLowEnergyConnectionParameters>());
}
