//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitcontrolstate_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitglobal_p.h>
#include <QtLabsStyleKit/QtLabsStyleKit>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitcontrolstate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/private/qqstylekitcontrolstate_p.h>
#include <QtLabsStyleKit/private/qqstylekitcontrol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/labs/stylekit/qqstylekitcontrolstate.cpp, line 137, as _ZNK22QQStyleKitControlState7controlEv
inline QQStyleKitControl *QQStyleKitControlState::control() const
{
    if (m_nestedState == QQSK::StateFlag::Normal) {
        Q_ASSERT(qobject_cast<const QQStyleKitControl *>(this));
        auto *self = const_cast<QQStyleKitControlState *>(this);
        return static_cast<QQStyleKitControl *>(self);
    }
    Q_ASSERT(qobject_cast<const QQStyleKitControl *>(parent()));
    return static_cast<QQStyleKitControl *>(parent());
}
//  -----------------------------------------------------------------------

//  const QMetaObject *QQStyleKitControlState::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QQStyleKitControlState10metaObjectEv(
    const QQStyleKitControlState *self) {
  return self->metaObject();
}

//  void *QQStyleKitControlState::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QQStyleKitControlState11qt_metacastEPKc(
    QQStyleKitControlState *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQStyleKitControlState::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQStyleKitControlState11qt_metacallEN11QMetaObject4CallEiPPv(
    QQStyleKitControlState *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QQSK::State QQStyleKitControlState::nestedState() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQStyleKitControlState11nestedStateEv(
    const QQStyleKitControlState *self) {
  return static_cast<int>(self->nestedState().toInt());
}

//  void QQStyleKitControlState::pressedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQStyleKitControlState14pressedChangedEv(
    QQStyleKitControlState *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQStyleKitControlState")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "pressedChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "pressedChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQStyleKitControlState::hoveredChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQStyleKitControlState14hoveredChangedEv(
    QQStyleKitControlState *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQStyleKitControlState")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "hoveredChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "hoveredChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQStyleKitControlState::focusedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQStyleKitControlState14focusedChangedEv(
    QQStyleKitControlState *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQStyleKitControlState")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "focusedChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "focusedChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQStyleKitControlState::checkedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQStyleKitControlState14checkedChangedEv(
    QQStyleKitControlState *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQStyleKitControlState")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "checkedChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "checkedChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQStyleKitControlState::disabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQStyleKitControlState15disabledChangedEv(
    QQStyleKitControlState *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQStyleKitControlState")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "disabledChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "disabledChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQStyleKitControlState::highlightedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQStyleKitControlState18highlightedChangedEv(
    QQStyleKitControlState *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQStyleKitControlState")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "highlightedChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "highlightedChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQStyleKitControlState::verticalChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQStyleKitControlState15verticalChangedEv(
    QQStyleKitControlState *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQStyleKitControlState")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "verticalChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "verticalChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQSK::State QQStyleKitControlState::m_nestedState
extern "C" Q_DECL_EXPORT
int ritual_get_22QQStyleKitControlState13m_nestedState(
    QQStyleKitControlState *self) {
  return static_cast<int>(self->m_nestedState.toInt());
}

//  writes the data member QQSK::State QQStyleKitControlState::m_nestedState
extern "C" Q_DECL_EXPORT
void ritual_set_22QQStyleKitControlState13m_nestedState(
    QQStyleKitControlState *self,
    int value) {
  self->m_nestedState = QFlags<QQSK::StateFlag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QQStyleKitControl *QQStyleKitControlState::control() const
extern "C" Q_DECL_EXPORT
QQStyleKitControl *ritual_ZNK22QQStyleKitControlState7controlEv(
    const QQStyleKitControlState *self) {
  return self->control();
}

//  reads the data member QMap<QQSK::StateFlag, QQStyleKitControlState *>
//      QQStyleKitControlState::m_nestedStateObjects
extern "C" Q_DECL_EXPORT
QMap<QQSK::StateFlag, QQStyleKitControlState *> *ritual_get_22QQStyleKitControlState20m_nestedStateObjects(
    QQStyleKitControlState *self) {
  return &self->m_nestedStateObjects;
}

//  writes the data member QMap<QQSK::StateFlag, QQStyleKitControlState *>
//      QQStyleKitControlState::m_nestedStateObjects
extern "C" Q_DECL_EXPORT
void ritual_set_22QQStyleKitControlState20m_nestedStateObjects(
    QQStyleKitControlState *self,
    const QMap<QQSK::StateFlag, QQStyleKitControlState *> *value) {
  self->m_nestedStateObjects = *value;
}

//  QMap<QQSK::StateFlag, QQStyleKitControlState *>: QMap<QQSK::StateFlag,
//      QQStyleKitControlState *>()
extern "C" Q_DECL_EXPORT
QMap<QQSK::StateFlag, QQStyleKitControlState *> *ritual_map_make_QMap_QQSK__StateFlag_QQStyleKitControlState_ptr() {
  return new QMap<QQSK::StateFlag, QQStyleKitControlState *>();
}

//  QMap<QQSK::StateFlag, QQStyleKitControlState *>: insert(const Key &key,
//      const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QQSK__StateFlag_QQStyleKitControlState_ptr(
    QMap<QQSK::StateFlag, QQStyleKitControlState *> *self,
    QQSK::StateFlag key,
    QQStyleKitControlState *value) {
  self->insert(key, value);
}

//  QMap<QQSK::StateFlag, QQStyleKitControlState *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QQSK__StateFlag_QQStyleKitControlState_ptr(
    const QMap<QQSK::StateFlag, QQStyleKitControlState *> *self) {
  return self->size();
}

//  QMap<QQSK::StateFlag, QQStyleKitControlState *>: the key at a place
extern "C" Q_DECL_EXPORT
QQSK::StateFlag ritual_map_key_QMap_QQSK__StateFlag_QQStyleKitControlState_ptr(
    const QMap<QQSK::StateFlag, QQStyleKitControlState *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<QQSK::StateFlag, QQStyleKitControlState *>: the value at a place
extern "C" Q_DECL_EXPORT
QQStyleKitControlState *ritual_map_value_QMap_QQSK__StateFlag_QQStyleKitControlState_ptr(
    const QMap<QQSK::StateFlag, QQStyleKitControlState *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<QQSK::StateFlag, QQStyleKitControlState *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QQSK__StateFlag_QQStyleKitControlState_ptr(
    const QMap<QQSK::StateFlag, QQStyleKitControlState *> *self,
    QQSK::StateFlag key) {
  return self->contains(key);
}

//  QMap<QQSK::StateFlag, QQStyleKitControlState *>: value(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
QQStyleKitControlState *ritual_map_get_QMap_QQSK__StateFlag_QQStyleKitControlState_ptr(
    const QMap<QQSK::StateFlag, QQStyleKitControlState *> *self,
    QQSK::StateFlag key) {
  return self->value(key);
}

//  QMap<QQSK::StateFlag, QQStyleKitControlState *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QQSK__StateFlag_QQStyleKitControlState_ptr(
    QMap<QQSK::StateFlag, QQStyleKitControlState *> *self) {
  delete self;
}
