//  Written by hand on 2026-11-25 from
//  Qt3DInput/6.12.0/Qt3DInput/private/qabstractphysicaldevicebackendnode_p_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  'AxisIdFilter' is a struct of data members: no function, constructor
//  or virtual function of it can be called, so no ritual is written.
//  Its header does not stand alone: Q_DECLARE_PUBLIC in it names
//  'QAbstractPhysicalDeviceBackendNode', which only the header of that
//  class declares, so that header is included first.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#include <Qt3DInput/private/qabstractphysicaldevicebackendnode_p.h>
#include <Qt3DInput/private/qabstractphysicaldevicebackendnode_p_p.h>

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#include <Qt3DInput/private/movingaverage_p.h>
#include <QtCore/qlist.h>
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

//  -----------------------------------------------------------------------

//  Qt3DInput::Input::AxisIdFilter::AxisIdFilter()
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisIdFilter *ritual_ZN9Qt3DInput5Input12AxisIdFilterC1Ev() {
  return new Qt3DInput::Input::AxisIdFilter();
}

//  Qt3DInput::Input::AxisIdFilter::AxisIdFilter(const
//      Qt3DInput::Input::AxisIdFilter &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisIdFilter *ritual_ZN9Qt3DInput5Input12AxisIdFilterC1ERKS1_(
    const Qt3DInput::Input::AxisIdFilter *other) {
  return new Qt3DInput::Input::AxisIdFilter(*other);
}

//  Qt3DInput::Input::AxisIdFilter::~AxisIdFilter()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input12AxisIdFilterD1Ev(
    Qt3DInput::Input::AxisIdFilter *self) {
  delete self;
}

//  reads the data member int
//      Qt3DInput::Input::AxisIdFilter::m_axisIdentifier
extern "C" Q_DECL_EXPORT
int ritual_get_9Qt3DInput5Input12AxisIdFilter16m_axisIdentifier(
    Qt3DInput::Input::AxisIdFilter *self) {
  return self->m_axisIdentifier;
}

//  writes the data member int
//      Qt3DInput::Input::AxisIdFilter::m_axisIdentifier
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input12AxisIdFilter16m_axisIdentifier(
    Qt3DInput::Input::AxisIdFilter *self,
    int value) {
  self->m_axisIdentifier = value;
}

//  reads the data member MovingAverage
//      Qt3DInput::Input::AxisIdFilter::m_filter
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::MovingAverage *ritual_get_9Qt3DInput5Input12AxisIdFilter8m_filter(
    Qt3DInput::Input::AxisIdFilter *self) {
  return &self->m_filter;
}

//  writes the data member MovingAverage
//      Qt3DInput::Input::AxisIdFilter::m_filter
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input12AxisIdFilter8m_filter(
    Qt3DInput::Input::AxisIdFilter *self,
    const Qt3DInput::Input::MovingAverage *value) {
  self->m_filter = *value;
}

//  QList<Qt3DInput::Input::AxisIdFilter>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DInput::Input::AxisIdFilter> *ritual_list_make_Qt3DInput__Input__AxisIdFilter() {
  return new QList<Qt3DInput::Input::AxisIdFilter>();
}

//  void QList<Qt3DInput::Input::AxisIdFilter>::append(const
//      Qt3DInput::Input::AxisIdFilter &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DInput__Input__AxisIdFilter(
    QList<Qt3DInput::Input::AxisIdFilter> *self,
    const Qt3DInput::Input::AxisIdFilter *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DInput::Input::AxisIdFilter>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DInput__Input__AxisIdFilter(
    const QList<Qt3DInput::Input::AxisIdFilter> *self) {
  return self->size();
}

//  const Qt3DInput::Input::AxisIdFilter
//      &QList<Qt3DInput::Input::AxisIdFilter>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisIdFilter *ritual_list_at_Qt3DInput__Input__AxisIdFilter(
    const QList<Qt3DInput::Input::AxisIdFilter> *self,
    long long index) {
  return new Qt3DInput::Input::AxisIdFilter(self->at(index));
}

//  QList<Qt3DInput::Input::AxisIdFilter>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DInput__Input__AxisIdFilter(
    QList<Qt3DInput::Input::AxisIdFilter> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::AxisIdFilter, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_AxisIdFilter() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::AxisIdFilter>());
}

//  the QMetaType of QList<Qt3DInput::Input::AxisIdFilter>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DInput__Input__AxisIdFilter() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DInput::Input::AxisIdFilter>>());
}

//  the QMetaSequence of QList<Qt3DInput::Input::AxisIdFilter>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DInput__Input__AxisIdFilter() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DInput::Input::AxisIdFilter>>());
}
