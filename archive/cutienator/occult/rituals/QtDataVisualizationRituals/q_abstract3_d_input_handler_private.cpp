//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/qabstract3dinputhandler_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/qabstract3dinputhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/qabstract3dinputhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/input/qabstract3dinputhandler.cpp, line 220, as _ZN30QAbstract3DInputHandlerPrivateC1EP23QAbstract3DInputHandler
inline QAbstract3DInputHandlerPrivate::QAbstract3DInputHandlerPrivate(QAbstract3DInputHandler *q) :
    q_ptr(q),
    m_prevDistance(0),
    m_previousInputPos(QPoint(0,0)),
    m_inputView(QAbstract3DInputHandler::InputViewNone),
    m_inputPosition(QPoint(0,0)),
    m_scene(0),
    m_isDefaultHandler(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/input/qabstract3dinputhandler.cpp, line 231, as _ZN30QAbstract3DInputHandlerPrivateD1Ev
inline QAbstract3DInputHandlerPrivate::~QAbstract3DInputHandlerPrivate()
{

}
//  -----------------------------------------------------------------------

//  QAbstract3DInputHandlerPrivate::QAbstract3DInputHandlerPrivate(QAbstract3
//      DInputHandler *q)
extern "C" Q_DECL_EXPORT
QAbstract3DInputHandlerPrivate *ritual_ZN30QAbstract3DInputHandlerPrivateC1EP23QAbstract3DInputHandler(
    QAbstract3DInputHandler *q) {
  return new QAbstract3DInputHandlerPrivate(q);
}

//  QAbstract3DInputHandlerPrivate::~QAbstract3DInputHandlerPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QAbstract3DInputHandlerPrivateD1Ev(
    QAbstract3DInputHandlerPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>

//  QAbstract3DInputHandlerPrivate::QAbstract3DInputHandlerPrivate(const
//      QAbstract3DInputHandlerPrivate &other)
extern "C" Q_DECL_EXPORT
QAbstract3DInputHandlerPrivate *ritual_ZN30QAbstract3DInputHandlerPrivateC1ERKS_(
    const QAbstract3DInputHandlerPrivate *other) {
  return new QAbstract3DInputHandlerPrivate(*other);
}

//  reads the data member QAbstract3DInputHandler *
//      QAbstract3DInputHandlerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QAbstract3DInputHandler *ritual_get_30QAbstract3DInputHandlerPrivate5q_ptr(
    QAbstract3DInputHandlerPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QAbstract3DInputHandler *
//      QAbstract3DInputHandlerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_30QAbstract3DInputHandlerPrivate5q_ptr(
    QAbstract3DInputHandlerPrivate *self,
    QAbstract3DInputHandler *value) {
  self->q_ptr = value;
}

//  reads the data member int QAbstract3DInputHandlerPrivate::m_prevDistance
extern "C" Q_DECL_EXPORT
int ritual_get_30QAbstract3DInputHandlerPrivate14m_prevDistance(
    QAbstract3DInputHandlerPrivate *self) {
  return self->m_prevDistance;
}

//  writes the data member int QAbstract3DInputHandlerPrivate::m_prevDistance
extern "C" Q_DECL_EXPORT
void ritual_set_30QAbstract3DInputHandlerPrivate14m_prevDistance(
    QAbstract3DInputHandlerPrivate *self,
    int value) {
  self->m_prevDistance = value;
}

//  reads the data member QPoint
//      QAbstract3DInputHandlerPrivate::m_previousInputPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_30QAbstract3DInputHandlerPrivate18m_previousInputPos(
    QAbstract3DInputHandlerPrivate *self) {
  return &self->m_previousInputPos;
}

//  writes the data member QPoint
//      QAbstract3DInputHandlerPrivate::m_previousInputPos
extern "C" Q_DECL_EXPORT
void ritual_set_30QAbstract3DInputHandlerPrivate18m_previousInputPos(
    QAbstract3DInputHandlerPrivate *self,
    const QPoint *value) {
  self->m_previousInputPos = *value;
}

//  reads the data member QAbstract3DInputHandler::InputView
//      QAbstract3DInputHandlerPrivate::m_inputView
extern "C" Q_DECL_EXPORT
QAbstract3DInputHandler::InputView ritual_get_30QAbstract3DInputHandlerPrivate11m_inputView(
    QAbstract3DInputHandlerPrivate *self) {
  return self->m_inputView;
}

//  writes the data member QAbstract3DInputHandler::InputView
//      QAbstract3DInputHandlerPrivate::m_inputView
extern "C" Q_DECL_EXPORT
void ritual_set_30QAbstract3DInputHandlerPrivate11m_inputView(
    QAbstract3DInputHandlerPrivate *self,
    QAbstract3DInputHandler::InputView value) {
  self->m_inputView = value;
}

//  reads the data member QPoint
//      QAbstract3DInputHandlerPrivate::m_inputPosition
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_30QAbstract3DInputHandlerPrivate15m_inputPosition(
    QAbstract3DInputHandlerPrivate *self) {
  return &self->m_inputPosition;
}

//  writes the data member QPoint
//      QAbstract3DInputHandlerPrivate::m_inputPosition
extern "C" Q_DECL_EXPORT
void ritual_set_30QAbstract3DInputHandlerPrivate15m_inputPosition(
    QAbstract3DInputHandlerPrivate *self,
    const QPoint *value) {
  self->m_inputPosition = *value;
}

//  reads the data member Q3DScene * QAbstract3DInputHandlerPrivate::m_scene
extern "C" Q_DECL_EXPORT
Q3DScene *ritual_get_30QAbstract3DInputHandlerPrivate7m_scene(
    QAbstract3DInputHandlerPrivate *self) {
  return self->m_scene;
}

//  writes the data member Q3DScene * QAbstract3DInputHandlerPrivate::m_scene
extern "C" Q_DECL_EXPORT
void ritual_set_30QAbstract3DInputHandlerPrivate7m_scene(
    QAbstract3DInputHandlerPrivate *self,
    Q3DScene *value) {
  self->m_scene = value;
}

//  reads the data member bool
//      QAbstract3DInputHandlerPrivate::m_isDefaultHandler
extern "C" Q_DECL_EXPORT
bool ritual_get_30QAbstract3DInputHandlerPrivate18m_isDefaultHandler(
    QAbstract3DInputHandlerPrivate *self) {
  return self->m_isDefaultHandler;
}

//  writes the data member bool
//      QAbstract3DInputHandlerPrivate::m_isDefaultHandler
extern "C" Q_DECL_EXPORT
void ritual_set_30QAbstract3DInputHandlerPrivate18m_isDefaultHandler(
    QAbstract3DInputHandlerPrivate *self,
    bool value) {
  self->m_isDefaultHandler = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstract3DInputHandlerPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstract3DInputHandlerPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstract3DInputHandlerPrivate>());
}
