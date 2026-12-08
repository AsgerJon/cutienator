//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformscreen.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformscreen.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  QPlatformPlaceholderScreen::QPlatformPlaceholderScreen(bool
//      virtualSibling)
extern "C" Q_DECL_EXPORT
QPlatformPlaceholderScreen *ritual_ZN26QPlatformPlaceholderScreenC1Eb(
    bool virtualSibling) {
  return new QPlatformPlaceholderScreen(virtualSibling);
}

//  bool QPlatformPlaceholderScreen::isPlaceholder() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QPlatformPlaceholderScreen13isPlaceholderEv(
    const QPlatformPlaceholderScreen *self) {
  return self->isPlaceholder();
}

//  QRect QPlatformPlaceholderScreen::geometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK26QPlatformPlaceholderScreen8geometryEv(
    const QPlatformPlaceholderScreen *self) {
  return new QRect(self->geometry());
}

//  QRect QPlatformPlaceholderScreen::availableGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK26QPlatformPlaceholderScreen17availableGeometryEv(
    const QPlatformPlaceholderScreen *self) {
  return new QRect(self->availableGeometry());
}

//  int QPlatformPlaceholderScreen::depth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QPlatformPlaceholderScreen5depthEv(
    const QPlatformPlaceholderScreen *self) {
  return self->depth();
}

//  QImage::Format QPlatformPlaceholderScreen::format() const
extern "C" Q_DECL_EXPORT
QImage::Format ritual_ZNK26QPlatformPlaceholderScreen6formatEv(
    const QPlatformPlaceholderScreen *self) {
  return self->format();
}

//  QList<QPlatformScreen *> QPlatformPlaceholderScreen::virtualSiblings()
//      const
extern "C" Q_DECL_EXPORT
QList<QPlatformScreen *> *ritual_ZNK26QPlatformPlaceholderScreen15virtualSiblingsEv(
    const QPlatformPlaceholderScreen *self) {
  return new QList<QPlatformScreen *>(self->virtualSiblings());
}

//  bool QPlatformPlaceholderScreen::isPlaceholder() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK26QPlatformPlaceholderScreen13isPlaceholderEv(
    const QPlatformPlaceholderScreen *self) {
  return self->QPlatformPlaceholderScreen::isPlaceholder();
}

//  QRect QPlatformPlaceholderScreen::geometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK26QPlatformPlaceholderScreen8geometryEv(
    const QPlatformPlaceholderScreen *self) {
  return new QRect(self->QPlatformPlaceholderScreen::geometry());
}

//  QRect QPlatformPlaceholderScreen::availableGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK26QPlatformPlaceholderScreen17availableGeometryEv(
    const QPlatformPlaceholderScreen *self) {
  return new QRect(self->QPlatformPlaceholderScreen::availableGeometry());
}

//  int QPlatformPlaceholderScreen::depth() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK26QPlatformPlaceholderScreen5depthEv(
    const QPlatformPlaceholderScreen *self) {
  return self->QPlatformPlaceholderScreen::depth();
}

//  QImage::Format QPlatformPlaceholderScreen::format() const
extern "C" Q_DECL_EXPORT
QImage::Format ritual_own_ZNK26QPlatformPlaceholderScreen6formatEv(
    const QPlatformPlaceholderScreen *self) {
  return self->QPlatformPlaceholderScreen::format();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QPlatformPlaceholderScreen::m_virtualSibling
extern "C" Q_DECL_EXPORT
bool ritual_get_26QPlatformPlaceholderScreen16m_virtualSibling(
    QPlatformPlaceholderScreen *self) {
  return self->m_virtualSibling;
}

//  writes the data member bool QPlatformPlaceholderScreen::m_virtualSibling
extern "C" Q_DECL_EXPORT
void ritual_set_26QPlatformPlaceholderScreen16m_virtualSibling(
    QPlatformPlaceholderScreen *self,
    bool value) {
  self->m_virtualSibling = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformPlaceholderScreen, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformPlaceholderScreen() {
  return new QMetaType(QMetaType::fromType<QPlatformPlaceholderScreen>());
}
