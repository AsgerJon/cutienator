//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qaudiohelpers_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qaudiohelpers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAudioHelperInternal::CatmullRomInterpolator::CatmullRomInterpolator(int
//      nChannels, int inputRate, int outputRate)
extern "C" Q_DECL_EXPORT
QAudioHelperInternal::CatmullRomInterpolator *ritual_ZN20QAudioHelperInternal22CatmullRomInterpolatorC1Eiii(
    int nChannels,
    int inputRate,
    int outputRate) {
  return new QAudioHelperInternal::CatmullRomInterpolator(
      nChannels,
      inputRate,
      outputRate);
}

//  QAudioHelperInternal::CatmullRomInterpolator::~CatmullRomInterpolator()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAudioHelperInternal22CatmullRomInterpolatorD1Ev(
    QAudioHelperInternal::CatmullRomInterpolator *self) {
  delete self;
}

//  void QAudioHelperInternal::CatmullRomInterpolator::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator5resetEv(
    QAudioHelperInternal::CatmullRomInterpolator *self) {
  self->reset();
}

//  void QAudioHelperInternal::CatmullRomInterpolator::advancePosition()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAudioHelperInternal22CatmullRomInterpolator15advancePositionEv(
    QAudioHelperInternal::CatmullRomInterpolator *self) {
  self->advancePosition();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int
//      QAudioHelperInternal::CatmullRomInterpolator::m_nChannels
extern "C" Q_DECL_EXPORT
int ritual_get_20QAudioHelperInternal22CatmullRomInterpolator11m_nChannels(
    QAudioHelperInternal::CatmullRomInterpolator *self) {
  return self->m_nChannels;
}

//  writes the data member int
//      QAudioHelperInternal::CatmullRomInterpolator::m_nChannels
extern "C" Q_DECL_EXPORT
void ritual_set_20QAudioHelperInternal22CatmullRomInterpolator11m_nChannels(
    QAudioHelperInternal::CatmullRomInterpolator *self,
    int value) {
  self->m_nChannels = value;
}

//  reads the data member float
//      QAudioHelperInternal::CatmullRomInterpolator::m_ratio
extern "C" Q_DECL_EXPORT
float ritual_get_20QAudioHelperInternal22CatmullRomInterpolator7m_ratio(
    QAudioHelperInternal::CatmullRomInterpolator *self) {
  return self->m_ratio;
}

//  writes the data member float
//      QAudioHelperInternal::CatmullRomInterpolator::m_ratio
extern "C" Q_DECL_EXPORT
void ritual_set_20QAudioHelperInternal22CatmullRomInterpolator7m_ratio(
    QAudioHelperInternal::CatmullRomInterpolator *self,
    float value) {
  self->m_ratio = value;
}

//  reads the data member qsizetype
//      QAudioHelperInternal::CatmullRomInterpolator::m_iPos
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QAudioHelperInternal22CatmullRomInterpolator6m_iPos(
    QAudioHelperInternal::CatmullRomInterpolator *self) {
  return self->m_iPos;
}

//  writes the data member qsizetype
//      QAudioHelperInternal::CatmullRomInterpolator::m_iPos
extern "C" Q_DECL_EXPORT
void ritual_set_20QAudioHelperInternal22CatmullRomInterpolator6m_iPos(
    QAudioHelperInternal::CatmullRomInterpolator *self,
    qsizetype value) {
  self->m_iPos = value;
}

//  reads the data member float
//      QAudioHelperInternal::CatmullRomInterpolator::m_fPos
extern "C" Q_DECL_EXPORT
float ritual_get_20QAudioHelperInternal22CatmullRomInterpolator6m_fPos(
    QAudioHelperInternal::CatmullRomInterpolator *self) {
  return self->m_fPos;
}

//  writes the data member float
//      QAudioHelperInternal::CatmullRomInterpolator::m_fPos
extern "C" Q_DECL_EXPORT
void ritual_set_20QAudioHelperInternal22CatmullRomInterpolator6m_fPos(
    QAudioHelperInternal::CatmullRomInterpolator *self,
    float value) {
  self->m_fPos = value;
}

//  reads the data member qsizetype
//      QAudioHelperInternal::CatmullRomInterpolator::m_inputFramesConsumed
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QAudioHelperInternal22CatmullRomInterpolator21m_inputFramesConsumed(
    QAudioHelperInternal::CatmullRomInterpolator *self) {
  return self->m_inputFramesConsumed;
}

//  writes the data member qsizetype
//      QAudioHelperInternal::CatmullRomInterpolator::m_inputFramesConsumed
extern "C" Q_DECL_EXPORT
void ritual_set_20QAudioHelperInternal22CatmullRomInterpolator21m_inputFramesConsumed(
    QAudioHelperInternal::CatmullRomInterpolator *self,
    qsizetype value) {
  self->m_inputFramesConsumed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAudioHelperInternal::CatmullRomInterpolator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudioHelperInternal_CatmullRomInterpolator() {
  return new QMetaType(QMetaType::fromType<QAudioHelperInternal::CatmullRomInterpolator>());
}
