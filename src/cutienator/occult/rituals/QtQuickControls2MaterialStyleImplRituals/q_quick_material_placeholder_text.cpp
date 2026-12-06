//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2MaterialStyleImpl/6.12.0/QtQuickControls2MaterialStyleImpl/private/qqui
//  ckmaterialplaceholdertext_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuickControls2MaterialStyleImpl/QtQuickControls2MaterialStyleImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2MaterialStyleImpl/6.12.0/QtQuickControls2MaterialStyleImpl/private/qquickmaterialplaceholdertext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2MaterialStyleImpl/private/qquickmaterialplaceholdertext_p.h>
#include <QtCore/qpropertyanimation.h>
#include <QtCore/qparallelanimationgroup.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#include <QtQml/qqmlinfo.h>
#include <QtQuickTemplates2/private/qquicktheme_p.h>
#include <QtQuickTemplates2/private/qquicktextarea_p.h>
#include <QtQuickTemplates2/private/qquicktextfield_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 113, as local:qquickmaterialplaceholdertext.cpp:controlTopInset
inline qreal controlTopInset(QQuickItem *textControl)
{
    if (const auto textArea = qobject_cast<QQuickTextArea *>(textControl))
        return textArea->topInset();

    if (const auto textField = qobject_cast<QQuickTextField *>(textControl))
        return textField->topInset();

    return 0;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 143, as _ZNK29QQuickMaterialPlaceholderText15floatingTargetYEv
inline qreal QQuickMaterialPlaceholderText::floatingTargetY() const
{
    // For filled text fields, the placeholder text sits just above
    // the text when floating.
    if (m_filled)
        return m_verticalPadding;

    // Outlined text fields have the placeaholder vertically centered
    // along the outline at the top.
    return (-m_largestHeight / 2.0) + controlTopInset(textControl());
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 322, as _ZN29QQuickMaterialPlaceholderText17componentCompleteEv
inline void QQuickMaterialPlaceholderText::componentComplete()
{
    QQuickPlaceholderText::componentComplete();

    adjustTransformOrigin();

    m_largestHeight = implicitHeight();
    if (m_largestHeight > 0) {
        emit largestHeightChanged();
    } else {
        qmlWarning(this) << "Expected implicitHeight of placeholder text" << text()
            << "to be greater than 0 by component completion!";
    }

    updateFocusAnimation();
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 37, as _ZNK29QQuickMaterialPlaceholderText8isFilledEv
inline bool QQuickMaterialPlaceholderText::isFilled() const
{
    return m_filled;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 42, as _ZN29QQuickMaterialPlaceholderText9setFilledEb
inline void QQuickMaterialPlaceholderText::setFilled(bool filled)
{
    if (filled == m_filled)
        return;

    m_filled = filled;
    update();
    void filledChanged();
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 170, as _ZNK29QQuickMaterialPlaceholderText13largestHeightEv
inline int QQuickMaterialPlaceholderText::largestHeight() const
{
    return m_largestHeight;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 52, as _ZNK29QQuickMaterialPlaceholderText21controlHasActiveFocusEv
inline bool QQuickMaterialPlaceholderText::controlHasActiveFocus() const
{
    return m_controlHasActiveFocus;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 67, as _ZNK29QQuickMaterialPlaceholderText14controlHasTextEv
inline bool QQuickMaterialPlaceholderText::controlHasText() const
{
    return m_controlHasText;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 175, as _ZNK29QQuickMaterialPlaceholderText31controlImplicitBackgroundHeightEv
inline qreal QQuickMaterialPlaceholderText::controlImplicitBackgroundHeight() const
{
    return m_controlImplicitBackgroundHeight;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 200, as _ZNK29QQuickMaterialPlaceholderText13controlHeightEv
inline qreal QQuickMaterialPlaceholderText::controlHeight() const
{
    return m_controlHeight;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 214, as _ZNK29QQuickMaterialPlaceholderText15verticalPaddingEv
inline qreal QQuickMaterialPlaceholderText::verticalPadding() const
{
    return m_verticalPadding;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 88, as _ZNK29QQuickMaterialPlaceholderText11shouldFloatEv
inline bool QQuickMaterialPlaceholderText::shouldFloat() const
{
    const bool controlHasActiveFocusOrText = m_controlHasActiveFocus || m_controlHasText;
    return m_filled
        ? controlHasActiveFocusOrText
        : !text().isEmpty() && controlHasActiveFocusOrText;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 96, as _ZNK29QQuickMaterialPlaceholderText13shouldAnimateEv
inline bool QQuickMaterialPlaceholderText::shouldAnimate() const
{
    return m_filled
        ? !m_controlHasText
        : !m_controlHasText && !text().isEmpty();
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 103, as _ZN29QQuickMaterialPlaceholderText7updateYEv
inline void QQuickMaterialPlaceholderText::updateY()
{
    setY(shouldFloat() ? floatingTargetY() : normalTargetY());
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 108, as _ZN29QQuickMaterialPlaceholderText7updateXEv
inline void QQuickMaterialPlaceholderText::updateX()
{
    setX(shouldFloat() ? floatingTargetX() : normalTargetX());
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 124, as _ZNK29QQuickMaterialPlaceholderText13normalTargetYEv
inline qreal QQuickMaterialPlaceholderText::normalTargetY() const
{
    auto *textArea = qobject_cast<QQuickTextArea *>(textControl());
    if (textArea && m_controlHeight >= textArea->implicitHeight()) {
        // TextArea can be multiple lines in height, and we want the
        // placeholder text to sit in the middle of its default-height
        // (one-line) if its explicit height is greater than or equal to its
        // implicit height - i.e. if it has room for it. If it doesn't have
        // room, just do what TextField does.
        // We should also account for any topInset the user might have specified,
        // which is useful to ensure that the text doesn't get clipped.
        return ((m_controlImplicitBackgroundHeight - m_largestHeight) / 2.0)
            + controlTopInset(textControl());
    }

    // When the placeholder text shouldn't float, it should sit in the middle of the TextField.
    return (m_controlHeight - height()) / 2.0;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 155, as _ZNK29QQuickMaterialPlaceholderText13normalTargetXEv
inline qreal QQuickMaterialPlaceholderText::normalTargetX() const
{
    return m_leftPadding;
}

//  from ../qtdeclarative/src/quickcontrols/material/impl/qquickmaterialplaceholdertext.cpp, line 160, as _ZNK29QQuickMaterialPlaceholderText15floatingTargetXEv
inline qreal QQuickMaterialPlaceholderText::floatingTargetX() const
{
    return m_floatingLeftPadding;
}
//  -----------------------------------------------------------------------

//  const QMetaObject *QQuickMaterialPlaceholderText::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK29QQuickMaterialPlaceholderText10metaObjectEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->metaObject();
}

//  void *QQuickMaterialPlaceholderText::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN29QQuickMaterialPlaceholderText11qt_metacastEPKc(
    QQuickMaterialPlaceholderText *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickMaterialPlaceholderText::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN29QQuickMaterialPlaceholderText11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickMaterialPlaceholderText *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  bool QQuickMaterialPlaceholderText::isFilled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QQuickMaterialPlaceholderText8isFilledEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->isFilled();
}

//  void QQuickMaterialPlaceholderText::setFilled(bool filled)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText9setFilledEb(
    QQuickMaterialPlaceholderText *self,
    bool filled) {
  self->setFilled(filled);
}

//  int QQuickMaterialPlaceholderText::largestHeight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QQuickMaterialPlaceholderText13largestHeightEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->largestHeight();
}

//  bool QQuickMaterialPlaceholderText::controlHasActiveFocus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QQuickMaterialPlaceholderText21controlHasActiveFocusEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->controlHasActiveFocus();
}

//  bool QQuickMaterialPlaceholderText::controlHasText() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QQuickMaterialPlaceholderText14controlHasTextEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->controlHasText();
}

//  qreal QQuickMaterialPlaceholderText::controlImplicitBackgroundHeight()
//      const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK29QQuickMaterialPlaceholderText31controlImplicitBackgroundHeightEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->controlImplicitBackgroundHeight();
}

//  qreal QQuickMaterialPlaceholderText::controlHeight() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK29QQuickMaterialPlaceholderText13controlHeightEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->controlHeight();
}

//  qreal QQuickMaterialPlaceholderText::verticalPadding() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK29QQuickMaterialPlaceholderText15verticalPaddingEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->verticalPadding();
}

//  void QQuickMaterialPlaceholderText::filledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText13filledChangedEv(
    QQuickMaterialPlaceholderText *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMaterialPlaceholderText")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "filledChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "filledChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMaterialPlaceholderText::largestHeightChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText20largestHeightChangedEv(
    QQuickMaterialPlaceholderText *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMaterialPlaceholderText")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "largestHeightChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "largestHeightChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMaterialPlaceholderText::controlHasActiveFocusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText28controlHasActiveFocusChangedEv(
    QQuickMaterialPlaceholderText *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMaterialPlaceholderText")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "controlHasActiveFocusChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "controlHasActiveFocusChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMaterialPlaceholderText::controlHasTextChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText21controlHasTextChangedEv(
    QQuickMaterialPlaceholderText *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMaterialPlaceholderText")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "controlHasTextChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "controlHasTextChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void
//      QQuickMaterialPlaceholderText::controlImplicitBackgroundHeightChanged
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText38controlImplicitBackgroundHeightChangedEv(
    QQuickMaterialPlaceholderText *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMaterialPlaceholderText")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "controlImplicitBackgroundHeightChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "controlImplicitBackgroundHeightChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMaterialPlaceholderText::verticalPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText22verticalPaddingChangedEv(
    QQuickMaterialPlaceholderText *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMaterialPlaceholderText")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "verticalPaddingChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "verticalPaddingChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMaterialPlaceholderText::adjustTransformOrigin()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText21adjustTransformOriginEv(
    QQuickMaterialPlaceholderText *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMaterialPlaceholderText")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "adjustTransformOrigin()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "adjustTransformOrigin()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  bool QQuickMaterialPlaceholderText::shouldFloat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QQuickMaterialPlaceholderText11shouldFloatEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->shouldFloat();
}

//  bool QQuickMaterialPlaceholderText::shouldAnimate() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QQuickMaterialPlaceholderText13shouldAnimateEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->shouldAnimate();
}

//  void QQuickMaterialPlaceholderText::updateY()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText7updateYEv(
    QQuickMaterialPlaceholderText *self) {
  self->updateY();
}

//  void QQuickMaterialPlaceholderText::updateX()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText7updateXEv(
    QQuickMaterialPlaceholderText *self) {
  self->updateX();
}

//  qreal QQuickMaterialPlaceholderText::normalTargetY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK29QQuickMaterialPlaceholderText13normalTargetYEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->normalTargetY();
}

//  qreal QQuickMaterialPlaceholderText::normalTargetX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK29QQuickMaterialPlaceholderText13normalTargetXEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->normalTargetX();
}

//  qreal QQuickMaterialPlaceholderText::floatingTargetX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK29QQuickMaterialPlaceholderText15floatingTargetXEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->floatingTargetX();
}

//  void QQuickMaterialPlaceholderText::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQuickMaterialPlaceholderText17componentCompleteEv(
    QQuickMaterialPlaceholderText *self) {
  self->componentComplete();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QQuickMaterialPlaceholderText::m_filled
extern "C" Q_DECL_EXPORT
bool ritual_get_29QQuickMaterialPlaceholderText8m_filled(
    QQuickMaterialPlaceholderText *self) {
  return self->m_filled;
}

//  writes the data member bool QQuickMaterialPlaceholderText::m_filled
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText8m_filled(
    QQuickMaterialPlaceholderText *self,
    bool value) {
  self->m_filled = value;
}

//  reads the data member bool
//      QQuickMaterialPlaceholderText::m_controlHasActiveFocus
extern "C" Q_DECL_EXPORT
bool ritual_get_29QQuickMaterialPlaceholderText23m_controlHasActiveFocus(
    QQuickMaterialPlaceholderText *self) {
  return self->m_controlHasActiveFocus;
}

//  writes the data member bool
//      QQuickMaterialPlaceholderText::m_controlHasActiveFocus
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText23m_controlHasActiveFocus(
    QQuickMaterialPlaceholderText *self,
    bool value) {
  self->m_controlHasActiveFocus = value;
}

//  reads the data member bool
//      QQuickMaterialPlaceholderText::m_controlHasText
extern "C" Q_DECL_EXPORT
bool ritual_get_29QQuickMaterialPlaceholderText16m_controlHasText(
    QQuickMaterialPlaceholderText *self) {
  return self->m_controlHasText;
}

//  writes the data member bool
//      QQuickMaterialPlaceholderText::m_controlHasText
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText16m_controlHasText(
    QQuickMaterialPlaceholderText *self,
    bool value) {
  self->m_controlHasText = value;
}

//  reads the data member int QQuickMaterialPlaceholderText::m_largestHeight
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuickMaterialPlaceholderText15m_largestHeight(
    QQuickMaterialPlaceholderText *self) {
  return self->m_largestHeight;
}

//  writes the data member int QQuickMaterialPlaceholderText::m_largestHeight
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText15m_largestHeight(
    QQuickMaterialPlaceholderText *self,
    int value) {
  self->m_largestHeight = value;
}

//  reads the data member qreal
//      QQuickMaterialPlaceholderText::m_verticalPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QQuickMaterialPlaceholderText17m_verticalPadding(
    QQuickMaterialPlaceholderText *self) {
  return self->m_verticalPadding;
}

//  writes the data member qreal
//      QQuickMaterialPlaceholderText::m_verticalPadding
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText17m_verticalPadding(
    QQuickMaterialPlaceholderText *self,
    qreal value) {
  self->m_verticalPadding = value;
}

//  reads the data member qreal
//      QQuickMaterialPlaceholderText::m_controlImplicitBackgroundHeight
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QQuickMaterialPlaceholderText33m_controlImplicitBackgroundHeight(
    QQuickMaterialPlaceholderText *self) {
  return self->m_controlImplicitBackgroundHeight;
}

//  writes the data member qreal
//      QQuickMaterialPlaceholderText::m_controlImplicitBackgroundHeight
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText33m_controlImplicitBackgroundHeight(
    QQuickMaterialPlaceholderText *self,
    qreal value) {
  self->m_controlImplicitBackgroundHeight = value;
}

//  reads the data member qreal
//      QQuickMaterialPlaceholderText::m_controlHeight
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QQuickMaterialPlaceholderText15m_controlHeight(
    QQuickMaterialPlaceholderText *self) {
  return self->m_controlHeight;
}

//  writes the data member qreal
//      QQuickMaterialPlaceholderText::m_controlHeight
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText15m_controlHeight(
    QQuickMaterialPlaceholderText *self,
    qreal value) {
  self->m_controlHeight = value;
}

//  reads the data member int QQuickMaterialPlaceholderText::m_leftPadding
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuickMaterialPlaceholderText13m_leftPadding(
    QQuickMaterialPlaceholderText *self) {
  return self->m_leftPadding;
}

//  writes the data member int QQuickMaterialPlaceholderText::m_leftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText13m_leftPadding(
    QQuickMaterialPlaceholderText *self,
    int value) {
  self->m_leftPadding = value;
}

//  reads the data member int
//      QQuickMaterialPlaceholderText::m_floatingLeftPadding
extern "C" Q_DECL_EXPORT
int ritual_get_29QQuickMaterialPlaceholderText21m_floatingLeftPadding(
    QQuickMaterialPlaceholderText *self) {
  return self->m_floatingLeftPadding;
}

//  writes the data member int
//      QQuickMaterialPlaceholderText::m_floatingLeftPadding
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText21m_floatingLeftPadding(
    QQuickMaterialPlaceholderText *self,
    int value) {
  self->m_floatingLeftPadding = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  qreal QQuickMaterialPlaceholderText::floatingTargetY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK29QQuickMaterialPlaceholderText15floatingTargetYEv(
    const QQuickMaterialPlaceholderText *self) {
  return self->floatingTargetY();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QParallelAnimationGroup>
//      QQuickMaterialPlaceholderText::m_focusAnimation
extern "C" Q_DECL_EXPORT
QParallelAnimationGroup *ritual_get_29QQuickMaterialPlaceholderText16m_focusAnimation(
    QQuickMaterialPlaceholderText *self) {
  return (self->m_focusAnimation).data();
}

//  writes the data member QPointer<QParallelAnimationGroup>
//      QQuickMaterialPlaceholderText::m_focusAnimation
extern "C" Q_DECL_EXPORT
void ritual_set_29QQuickMaterialPlaceholderText16m_focusAnimation(
    QQuickMaterialPlaceholderText *self,
    QParallelAnimationGroup *value) {
  self->m_focusAnimation = QPointer<QParallelAnimationGroup>(value);
}
