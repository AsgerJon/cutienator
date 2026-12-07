//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/movingaverage_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/movingaverage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/movingaverage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/backend/movingaverage.cpp, line 11, as _ZN9Qt3DInput5Input13MovingAverageC1Ej
namespace Qt3DInput::Input {
inline MovingAverage::MovingAverage(unsigned int samples)
    : m_maxSampleCount(samples)
    , m_sampleCount(0)
    , m_currentSample(0)
    , m_total(0.0f)
    , m_samples(samples)
{
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/movingaverage.cpp, line 20, as _ZN9Qt3DInput5Input13MovingAverage9addSampleEf
namespace Qt3DInput::Input {
inline void MovingAverage::addSample(float sample)
{
    if (m_sampleCount == m_maxSampleCount)
        m_total -= m_samples[m_currentSample];
    else
        ++m_sampleCount;

    m_samples[m_currentSample] = sample;
    m_total += sample;
    ++m_currentSample;
    if (m_currentSample >= m_maxSampleCount)
        m_currentSample = 0;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/movingaverage.cpp, line 34, as _ZNK9Qt3DInput5Input13MovingAverage7averageEv
namespace Qt3DInput::Input {
inline float MovingAverage::average() const
{
    return m_sampleCount ? m_total / static_cast<float>(m_sampleCount) : 0.0f;
}
}  // namespace Qt3DInput::Input
//  -----------------------------------------------------------------------

//  Qt3DInput::Input::MovingAverage::MovingAverage(unsigned int samples)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::MovingAverage *ritual_ZN9Qt3DInput5Input13MovingAverageC1Ej(
    unsigned int samples) {
  return new Qt3DInput::Input::MovingAverage(samples);
}

//  void Qt3DInput::Input::MovingAverage::addSample(float sample)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input13MovingAverage9addSampleEf(
    Qt3DInput::Input::MovingAverage *self,
    float sample) {
  self->addSample(sample);
}

//  float Qt3DInput::Input::MovingAverage::average() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9Qt3DInput5Input13MovingAverage7averageEv(
    const Qt3DInput::Input::MovingAverage *self) {
  return self->average();
}

//  Qt3DInput::Input::MovingAverage::~MovingAverage()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input13MovingAverageD1Ev(
    Qt3DInput::Input::MovingAverage *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DInput::Input::MovingAverage::MovingAverage(const
//      Qt3DInput::Input::MovingAverage &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::MovingAverage *ritual_ZN9Qt3DInput5Input13MovingAverageC1ERKS1_(
    const Qt3DInput::Input::MovingAverage *other) {
  return new Qt3DInput::Input::MovingAverage(*other);
}

//  reads the data member unsigned int
//      Qt3DInput::Input::MovingAverage::m_maxSampleCount
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_9Qt3DInput5Input13MovingAverage16m_maxSampleCount(
    Qt3DInput::Input::MovingAverage *self) {
  return self->m_maxSampleCount;
}

//  writes the data member unsigned int
//      Qt3DInput::Input::MovingAverage::m_maxSampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input13MovingAverage16m_maxSampleCount(
    Qt3DInput::Input::MovingAverage *self,
    unsigned int value) {
  self->m_maxSampleCount = value;
}

//  reads the data member unsigned int
//      Qt3DInput::Input::MovingAverage::m_sampleCount
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_9Qt3DInput5Input13MovingAverage13m_sampleCount(
    Qt3DInput::Input::MovingAverage *self) {
  return self->m_sampleCount;
}

//  writes the data member unsigned int
//      Qt3DInput::Input::MovingAverage::m_sampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input13MovingAverage13m_sampleCount(
    Qt3DInput::Input::MovingAverage *self,
    unsigned int value) {
  self->m_sampleCount = value;
}

//  reads the data member unsigned int
//      Qt3DInput::Input::MovingAverage::m_currentSample
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_9Qt3DInput5Input13MovingAverage15m_currentSample(
    Qt3DInput::Input::MovingAverage *self) {
  return self->m_currentSample;
}

//  writes the data member unsigned int
//      Qt3DInput::Input::MovingAverage::m_currentSample
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input13MovingAverage15m_currentSample(
    Qt3DInput::Input::MovingAverage *self,
    unsigned int value) {
  self->m_currentSample = value;
}

//  reads the data member float Qt3DInput::Input::MovingAverage::m_total
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput5Input13MovingAverage7m_total(
    Qt3DInput::Input::MovingAverage *self) {
  return self->m_total;
}

//  writes the data member float Qt3DInput::Input::MovingAverage::m_total
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input13MovingAverage7m_total(
    Qt3DInput::Input::MovingAverage *self,
    float value) {
  self->m_total = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::MovingAverage, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_MovingAverage() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::MovingAverage>());
}
