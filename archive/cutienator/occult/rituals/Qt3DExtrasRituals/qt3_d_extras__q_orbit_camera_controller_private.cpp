//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qorbitcameracontroller_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qorbitcameracontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qabstractcameracontroller.h>
#include <Qt3DExtras/private/qabstractcameracontroller_p.h>
#include <Qt3DRender/QCamera>
#include <Qt3DInput/QAxis>
#include <Qt3DInput/QAnalogAxisInput>
#include <Qt3DInput/QButtonAxisInput>
#include <Qt3DInput/QAction>
#include <Qt3DInput/QActionInput>
#include <Qt3DInput/QLogicalDevice>
#include <Qt3DInput/QKeyboardDevice>
#include <Qt3DInput/QMouseDevice>
#include <Qt3DInput/QMouseEvent>
#include <Qt3DLogic/QFrameAction>
#include <QtCore/QtGlobal>
#include <Qt3DExtras/qorbitcameracontroller.h>
#include <Qt3DExtras/private/qorbitcameracontroller_p.h>
#include <Qt3DRender/QCamera>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/defaults/qabstractcameracontroller.cpp, line 24, as _ZN10Qt3DExtras32QAbstractCameraControllerPrivateC2Ev
namespace Qt3DExtras {
inline QAbstractCameraControllerPrivate::QAbstractCameraControllerPrivate()
    : Qt3DCore::QEntityPrivate()
    , m_camera(nullptr)
    , m_leftMouseButtonAction(new Qt3DInput::QAction())
    , m_middleMouseButtonAction(new Qt3DInput::QAction())
    , m_rightMouseButtonAction(new Qt3DInput::QAction())
    , m_altButtonAction(new Qt3DInput::QAction())
    , m_shiftButtonAction(new Qt3DInput::QAction())
    , m_escapeButtonAction(new Qt3DInput::QAction())
    , m_rxAxis(new Qt3DInput::QAxis())
    , m_ryAxis(new Qt3DInput::QAxis())
    , m_txAxis(new Qt3DInput::QAxis())
    , m_tyAxis(new Qt3DInput::QAxis())
    , m_tzAxis(new Qt3DInput::QAxis())
    , m_leftMouseButtonInput(new Qt3DInput::QActionInput())
    , m_middleMouseButtonInput(new Qt3DInput::QActionInput())
    , m_rightMouseButtonInput(new Qt3DInput::QActionInput())
    , m_altButtonInput(new Qt3DInput::QActionInput())
    , m_shiftButtonInput(new Qt3DInput::QActionInput())
    , m_escapeButtonInput(new Qt3DInput::QActionInput())
    , m_mouseRxInput(new Qt3DInput::QAnalogAxisInput())
    , m_mouseRyInput(new Qt3DInput::QAnalogAxisInput())
    , m_mouseTzXInput(new Qt3DInput::QAnalogAxisInput())
    , m_mouseTzYInput(new Qt3DInput::QAnalogAxisInput())
    , m_keyboardTxPosInput(new Qt3DInput::QButtonAxisInput())
    , m_keyboardTyPosInput(new Qt3DInput::QButtonAxisInput())
    , m_keyboardTzPosInput(new Qt3DInput::QButtonAxisInput())
    , m_keyboardTxNegInput(new Qt3DInput::QButtonAxisInput())
    , m_keyboardTyNegInput(new Qt3DInput::QButtonAxisInput())
    , m_keyboardTzNegInput(new Qt3DInput::QButtonAxisInput())
    , m_keyboardDevice(new Qt3DInput::QKeyboardDevice())
    , m_mouseDevice(new Qt3DInput::QMouseDevice())
    , m_logicalDevice(new Qt3DInput::QLogicalDevice())
    , m_frameAction(new Qt3DLogic::QFrameAction())
    , m_linearSpeed(10.0f)
    , m_lookSpeed(180.0f)
    , m_acceleration(-1.0f)
    , m_deceleration(-1.0f)
    , m_sceneUp(0.0f, 1.0f, 0.0f)
{}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qorbitcameracontroller.cpp, line 13, as _ZN10Qt3DExtras29QOrbitCameraControllerPrivateC1Ev
namespace Qt3DExtras {
inline QOrbitCameraControllerPrivate::QOrbitCameraControllerPrivate()
    : m_zoomInLimit(2.0f)
    , m_upVector(0.0f, 1.0f, 0.0f)
    , m_inverseXTranslate(false)
    , m_inverseYTranslate(false)
    , m_inversePan(false)
    , m_inverseTilt(false)
    , m_zoomTranslateViewCenter(true)
{}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  QOrbitCameraController
//      *Qt3DExtras::QOrbitCameraControllerPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QOrbitCameraController *ritual_ZN10Qt3DExtras29QOrbitCameraControllerPrivate6q_funcEv(
    Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return self->q_func();
}

//  const QOrbitCameraController
//      *Qt3DExtras::QOrbitCameraControllerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QOrbitCameraController *ritual_ZNK10Qt3DExtras29QOrbitCameraControllerPrivate6q_funcEv(
    const Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return self->q_func();
}

//  Qt3DExtras::QOrbitCameraControllerPrivate::QOrbitCameraControllerPrivate(
//      )
extern "C" Q_DECL_EXPORT
Qt3DExtras::QOrbitCameraControllerPrivate *ritual_ZN10Qt3DExtras29QOrbitCameraControllerPrivateC1Ev() {
  return new Qt3DExtras::QOrbitCameraControllerPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  reads the data member float
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomInLimit
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate13m_zoomInLimit(
    Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return self->m_zoomInLimit;
}

//  writes the data member float
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomInLimit
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate13m_zoomInLimit(
    Qt3DExtras::QOrbitCameraControllerPrivate *self,
    float value) {
  self->m_zoomInLimit = value;
}

//  reads the data member QVector3D
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_upVector
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate10m_upVector(
    Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return &self->m_upVector;
}

//  writes the data member QVector3D
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_upVector
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate10m_upVector(
    Qt3DExtras::QOrbitCameraControllerPrivate *self,
    const QVector3D *value) {
  self->m_upVector = *value;
}

//  reads the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseXTranslate
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate19m_inverseXTranslate(
    Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return self->m_inverseXTranslate;
}

//  writes the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseXTranslate
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate19m_inverseXTranslate(
    Qt3DExtras::QOrbitCameraControllerPrivate *self,
    bool value) {
  self->m_inverseXTranslate = value;
}

//  reads the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseYTranslate
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate19m_inverseYTranslate(
    Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return self->m_inverseYTranslate;
}

//  writes the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseYTranslate
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate19m_inverseYTranslate(
    Qt3DExtras::QOrbitCameraControllerPrivate *self,
    bool value) {
  self->m_inverseYTranslate = value;
}

//  reads the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_inversePan
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate12m_inversePan(
    Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return self->m_inversePan;
}

//  writes the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_inversePan
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate12m_inversePan(
    Qt3DExtras::QOrbitCameraControllerPrivate *self,
    bool value) {
  self->m_inversePan = value;
}

//  reads the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseTilt
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate13m_inverseTilt(
    Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return self->m_inverseTilt;
}

//  writes the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_inverseTilt
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate13m_inverseTilt(
    Qt3DExtras::QOrbitCameraControllerPrivate *self,
    bool value) {
  self->m_inverseTilt = value;
}

//  reads the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomTranslateViewCenter
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate25m_zoomTranslateViewCenter(
    Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return self->m_zoomTranslateViewCenter;
}

//  writes the data member bool
//      Qt3DExtras::QOrbitCameraControllerPrivate::m_zoomTranslateViewCenter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate25m_zoomTranslateViewCenter(
    Qt3DExtras::QOrbitCameraControllerPrivate *self,
    bool value) {
  self->m_zoomTranslateViewCenter = value;
}

//  reads the data member QOrbitCameraController *
//      Qt3DExtras::QOrbitCameraControllerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
Qt3DExtras::QOrbitCameraController *ritual_get_10Qt3DExtras29QOrbitCameraControllerPrivate5q_ptr(
    Qt3DExtras::QOrbitCameraControllerPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QOrbitCameraController *
//      Qt3DExtras::QOrbitCameraControllerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras29QOrbitCameraControllerPrivate5q_ptr(
    Qt3DExtras::QOrbitCameraControllerPrivate *self,
    Qt3DExtras::QOrbitCameraController *value) {
  self->q_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QOrbitCameraControllerPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QOrbitCameraControllerPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QOrbitCameraControllerPrivate>());
}
