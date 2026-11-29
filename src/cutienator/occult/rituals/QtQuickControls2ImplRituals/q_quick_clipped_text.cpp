//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2Impl/6.12.0/QtQuickControls2Impl/private/qquickclippedtext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qtquickcontrols2implglobal_p.h>
#include <QtQuickControls2Impl/QtQuickControls2Impl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qquickclippedtext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>

//  const QMetaObject *QQuickClippedText::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QQuickClippedText10metaObjectEv(
    const QQuickClippedText *self) {
  return self->metaObject();
}

//  void *QQuickClippedText::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QQuickClippedText11qt_metacastEPKc(
    QQuickClippedText *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickClippedText::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQuickClippedText11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickClippedText *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickClippedText::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQuickClippedText2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickClippedText::tr(s, c, n));
}

//  QQuickClippedText::QQuickClippedText(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickClippedText *ritual_ZN17QQuickClippedTextC1EP10QQuickItem(
    QQuickItem *parent) {
  return new QQuickClippedText(parent);
}

//  qreal QQuickClippedText::clipX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickClippedText5clipXEv(const QQuickClippedText *self) {
  return self->clipX();
}

//  void QQuickClippedText::setClipX(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickClippedText8setClipXEd(
    QQuickClippedText *self,
    qreal x) {
  self->setClipX(x);
}

//  qreal QQuickClippedText::clipY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickClippedText5clipYEv(const QQuickClippedText *self) {
  return self->clipY();
}

//  void QQuickClippedText::setClipY(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickClippedText8setClipYEd(
    QQuickClippedText *self,
    qreal y) {
  self->setClipY(y);
}

//  qreal QQuickClippedText::clipWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickClippedText9clipWidthEv(
    const QQuickClippedText *self) {
  return self->clipWidth();
}

//  void QQuickClippedText::setClipWidth(qreal width)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickClippedText12setClipWidthEd(
    QQuickClippedText *self,
    qreal width) {
  self->setClipWidth(width);
}

//  qreal QQuickClippedText::clipHeight() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickClippedText10clipHeightEv(
    const QQuickClippedText *self) {
  return self->clipHeight();
}

//  void QQuickClippedText::setClipHeight(qreal height)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickClippedText13setClipHeightEd(
    QQuickClippedText *self,
    qreal height) {
  self->setClipHeight(height);
}

//  QRectF QQuickClippedText::clipRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QQuickClippedText8clipRectEv(
    const QQuickClippedText *self) {
  return new QRectF(self->clipRect());
}

//  void QQuickClippedText::markClipDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickClippedText13markClipDirtyEv(QQuickClippedText *self) {
  self->markClipDirty();
}

//  QRectF QQuickClippedText::clipRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK17QQuickClippedText8clipRectEv(
    const QQuickClippedText *self) {
  return new QRectF(self->QQuickClippedText::clipRect());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QQuickClippedText::m_hasClipWidth
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickClippedText14m_hasClipWidth(
    QQuickClippedText *self) {
  return self->m_hasClipWidth;
}

//  writes the data member bool QQuickClippedText::m_hasClipWidth
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickClippedText14m_hasClipWidth(
    QQuickClippedText *self,
    bool value) {
  self->m_hasClipWidth = value;
}

//  reads the data member bool QQuickClippedText::m_hasClipHeight
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickClippedText15m_hasClipHeight(
    QQuickClippedText *self) {
  return self->m_hasClipHeight;
}

//  writes the data member bool QQuickClippedText::m_hasClipHeight
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickClippedText15m_hasClipHeight(
    QQuickClippedText *self,
    bool value) {
  self->m_hasClipHeight = value;
}

//  reads the data member qreal QQuickClippedText::m_clipX
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickClippedText7m_clipX(QQuickClippedText *self) {
  return self->m_clipX;
}

//  writes the data member qreal QQuickClippedText::m_clipX
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickClippedText7m_clipX(
    QQuickClippedText *self,
    qreal value) {
  self->m_clipX = value;
}

//  reads the data member qreal QQuickClippedText::m_clipY
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickClippedText7m_clipY(QQuickClippedText *self) {
  return self->m_clipY;
}

//  writes the data member qreal QQuickClippedText::m_clipY
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickClippedText7m_clipY(
    QQuickClippedText *self,
    qreal value) {
  self->m_clipY = value;
}

//  reads the data member qreal QQuickClippedText::m_clipWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickClippedText11m_clipWidth(QQuickClippedText *self) {
  return self->m_clipWidth;
}

//  writes the data member qreal QQuickClippedText::m_clipWidth
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickClippedText11m_clipWidth(
    QQuickClippedText *self,
    qreal value) {
  self->m_clipWidth = value;
}

//  reads the data member qreal QQuickClippedText::m_clipHeight
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickClippedText12m_clipHeight(QQuickClippedText *self) {
  return self->m_clipHeight;
}

//  writes the data member qreal QQuickClippedText::m_clipHeight
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickClippedText12m_clipHeight(
    QQuickClippedText *self,
    qreal value) {
  self->m_clipHeight = value;
}
