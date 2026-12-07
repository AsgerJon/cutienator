//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/axissetting_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/axissetting_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QList>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/axissetting_p.h>
#include <Qt3DInput/qaxissetting.h>
#include <Qt3DInput/private/qaxissetting_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/input/backend/axissetting.cpp, line 15, as _ZN9Qt3DInput5Input11AxisSettingC1Ev
namespace Qt3DInput::Input {
inline AxisSetting::AxisSetting()
    : BackendNode()
    , m_deadZoneRadius(0.0f)
    , m_smooth(false)
{
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/axissetting.cpp, line 22, as _ZN9Qt3DInput5Input11AxisSetting7cleanupEv
namespace Qt3DInput::Input {
inline void AxisSetting::cleanup()
{
    QBackendNode::setEnabled(false);
    m_deadZoneRadius = 0.0f;
    m_axes.clear();
    m_smooth = false;
}
}  // namespace Qt3DInput::Input

//  from ../qt3d/src/input/backend/axissetting.cpp, line 30, as _ZN9Qt3DInput5Input11AxisSetting16syncFromFrontEndEPKN8Qt3DCore5QNodeEb
namespace Qt3DInput::Input {
inline void AxisSetting::syncFromFrontEnd(const Qt3DCore::QNode *frontEnd, bool firstTime)
{
    BackendNode::syncFromFrontEnd(frontEnd, firstTime);
    const QAxisSetting *node = qobject_cast<const QAxisSetting *>(frontEnd);
    if (!node)
        return;

    m_deadZoneRadius = node->deadZoneRadius();
    m_axes = node->axes();
    m_smooth = node->isSmoothEnabled();
}
}  // namespace Qt3DInput::Input
//  -----------------------------------------------------------------------

//  Qt3DInput::Input::AxisSetting::AxisSetting()
extern "C" Q_DECL_EXPORT
Qt3DInput::Input::AxisSetting *ritual_ZN9Qt3DInput5Input11AxisSettingC1Ev() {
  return new Qt3DInput::Input::AxisSetting();
}

//  void Qt3DInput::Input::AxisSetting::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input11AxisSetting7cleanupEv(
    Qt3DInput::Input::AxisSetting *self) {
  self->cleanup();
}

//  float Qt3DInput::Input::AxisSetting::deadZoneRadius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9Qt3DInput5Input11AxisSetting14deadZoneRadiusEv(
    const Qt3DInput::Input::AxisSetting *self) {
  return self->deadZoneRadius();
}

//  QList<int> Qt3DInput::Input::AxisSetting::axes() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK9Qt3DInput5Input11AxisSetting4axesEv(
    const Qt3DInput::Input::AxisSetting *self) {
  return new QList<int>(self->axes());
}

//  bool Qt3DInput::Input::AxisSetting::isSmoothEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9Qt3DInput5Input11AxisSetting15isSmoothEnabledEv(
    const Qt3DInput::Input::AxisSetting *self) {
  return self->isSmoothEnabled();
}

//  void Qt3DInput::Input::AxisSetting::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput5Input11AxisSetting16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DInput::Input::AxisSetting *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  void Qt3DInput::Input::AxisSetting::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9Qt3DInput5Input11AxisSetting16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DInput::Input::AxisSetting *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DInput::Input::AxisSetting::syncFromFrontEnd(frontEnd, firstTime);
}

//  a QList<int> a ritual of Qt3DInput::Input::AxisSetting gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DInput_Input_AxisSetting__QList_int(QList<int> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float
//      Qt3DInput::Input::AxisSetting::m_deadZoneRadius
extern "C" Q_DECL_EXPORT
float ritual_get_9Qt3DInput5Input11AxisSetting16m_deadZoneRadius(
    Qt3DInput::Input::AxisSetting *self) {
  return self->m_deadZoneRadius;
}

//  writes the data member float
//      Qt3DInput::Input::AxisSetting::m_deadZoneRadius
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11AxisSetting16m_deadZoneRadius(
    Qt3DInput::Input::AxisSetting *self,
    float value) {
  self->m_deadZoneRadius = value;
}

//  reads the data member QList<int> Qt3DInput::Input::AxisSetting::m_axes
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_9Qt3DInput5Input11AxisSetting6m_axes(
    Qt3DInput::Input::AxisSetting *self) {
  return &self->m_axes;
}

//  writes the data member QList<int> Qt3DInput::Input::AxisSetting::m_axes
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11AxisSetting6m_axes(
    Qt3DInput::Input::AxisSetting *self,
    const QList<int> *value) {
  self->m_axes = *value;
}

//  reads the data member bool Qt3DInput::Input::AxisSetting::m_smooth
extern "C" Q_DECL_EXPORT
bool ritual_get_9Qt3DInput5Input11AxisSetting8m_smooth(
    Qt3DInput::Input::AxisSetting *self) {
  return self->m_smooth;
}

//  writes the data member bool Qt3DInput::Input::AxisSetting::m_smooth
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput5Input11AxisSetting8m_smooth(
    Qt3DInput::Input::AxisSetting *self,
    bool value) {
  self->m_smooth = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::Input::AxisSetting, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_Input_AxisSetting() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::Input::AxisSetting>());
}
