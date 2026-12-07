//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qbuttongroup_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(buttongroup)
#if QT_CONFIG(buttongroup)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(buttongroup)
#include <QtWidgets/qbuttongroup.h>
#endif
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qbuttongroup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qbuttongroup_p.h>
#include <QtWidgets/private/qabstractbutton_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/widgets/qbuttongroup.cpp, line 12, as _ZN19QButtonGroupPrivate19detectCheckedButtonEv
inline void QButtonGroupPrivate::detectCheckedButton()
{
    QAbstractButton *previous = checkedButton;
    checkedButton = nullptr;
    if (exclusive)
        return;
    for (int i = 0; i < buttonList.size(); i++) {
        if (buttonList.at(i) != previous && buttonList.at(i)->isChecked()) {
            checkedButton = buttonList.at(i);
            return;
        }
    }
}
//  -----------------------------------------------------------------------

//  A QButtonGroupPrivate that Python can take functions over in. Every QButtonGroupPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQButtonGroupPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQButtonGroupPrivate : public QButtonGroupPrivate {
public:
  using QButtonGroupPrivate::QButtonGroupPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQButtonGroupPrivateCall0 cuteCall = reinterpret_cast<CuteQButtonGroupPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QButtonGroup *QButtonGroupPrivate::q_func()
extern "C" Q_DECL_EXPORT
QButtonGroup *ritual_ZN19QButtonGroupPrivate6q_funcEv(
    QButtonGroupPrivate *self) {
  return self->q_func();
}

//  const QButtonGroup *QButtonGroupPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QButtonGroup *ritual_ZNK19QButtonGroupPrivate6q_funcEv(
    const QButtonGroupPrivate *self) {
  return self->q_func();
}

//  QButtonGroupPrivate::QButtonGroupPrivate()
extern "C" Q_DECL_EXPORT
QButtonGroupPrivate *ritual_ZN19QButtonGroupPrivateC1Ev() {
  return new CuteQButtonGroupPrivate();
}

//  void QButtonGroupPrivate::detectCheckedButton()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QButtonGroupPrivate19detectCheckedButtonEv(
    QButtonGroupPrivate *self) {
  self->detectCheckedButton();
}

#endif  // QT_CONFIG(buttongroup)
#endif  // QT_CONFIG(buttongroup)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(buttongroup)
#if QT_CONFIG(buttongroup)
#include <QtWidgets/qabstractbutton.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QAbstractButton *>
//      QButtonGroupPrivate::buttonList
extern "C" Q_DECL_EXPORT
QList<QAbstractButton *> *ritual_get_19QButtonGroupPrivate10buttonList(
    QButtonGroupPrivate *self) {
  return &self->buttonList;
}

//  writes the data member QList<QAbstractButton *>
//      QButtonGroupPrivate::buttonList
extern "C" Q_DECL_EXPORT
void ritual_set_19QButtonGroupPrivate10buttonList(
    QButtonGroupPrivate *self,
    const QList<QAbstractButton *> *value) {
  self->buttonList = *value;
}

//  reads the data member bool QButtonGroupPrivate::exclusive
extern "C" Q_DECL_EXPORT
bool ritual_get_19QButtonGroupPrivate9exclusive(QButtonGroupPrivate *self) {
  return self->exclusive;
}

//  writes the data member bool QButtonGroupPrivate::exclusive
extern "C" Q_DECL_EXPORT
void ritual_set_19QButtonGroupPrivate9exclusive(
    QButtonGroupPrivate *self,
    bool value) {
  self->exclusive = value;
}

#endif  // QT_CONFIG(buttongroup)
#endif  // QT_CONFIG(buttongroup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(buttongroup)
#if QT_CONFIG(buttongroup)

//  reads the data member QHash<QAbstractButton *, int>
//      QButtonGroupPrivate::mapping
extern "C" Q_DECL_EXPORT
QHash<QAbstractButton *, int> *ritual_get_19QButtonGroupPrivate7mapping(
    QButtonGroupPrivate *self) {
  return &self->mapping;
}

//  writes the data member QHash<QAbstractButton *, int>
//      QButtonGroupPrivate::mapping
extern "C" Q_DECL_EXPORT
void ritual_set_19QButtonGroupPrivate7mapping(
    QButtonGroupPrivate *self,
    const QHash<QAbstractButton *, int> *value) {
  self->mapping = *value;
}

#endif  // QT_CONFIG(buttongroup)
#endif  // QT_CONFIG(buttongroup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(buttongroup)
#if QT_CONFIG(buttongroup)

//  reads the data member QPointer<QAbstractButton>
//      QButtonGroupPrivate::checkedButton
extern "C" Q_DECL_EXPORT
QAbstractButton *ritual_get_19QButtonGroupPrivate13checkedButton(
    QButtonGroupPrivate *self) {
  return (self->checkedButton).data();
}

//  writes the data member QPointer<QAbstractButton>
//      QButtonGroupPrivate::checkedButton
extern "C" Q_DECL_EXPORT
void ritual_set_19QButtonGroupPrivate13checkedButton(
    QButtonGroupPrivate *self,
    QAbstractButton *value) {
  self->checkedButton = QPointer<QAbstractButton>(value);
}

#endif  // QT_CONFIG(buttongroup)
#endif  // QT_CONFIG(buttongroup)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(buttongroup)
#if QT_CONFIG(buttongroup)

//  a Python function taken by a CuteQButtonGroupPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QButtonGroupPrivate(
    QButtonGroupPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQButtonGroupPrivate *>(self)->take(key, call);
}

//  the QMetaType of QButtonGroupPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QButtonGroupPrivate() {
  return new QMetaType(QMetaType::fromType<QButtonGroupPrivate>());
}

#endif  // QT_CONFIG(buttongroup)
#endif  // QT_CONFIG(buttongroup)
