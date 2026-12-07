//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qiconengine.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qiconengine.h>

//  QIconEngine::ScaledPixmapArgument::~ScaledPixmapArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconEngine20ScaledPixmapArgumentD1Ev(
    QIconEngine::ScaledPixmapArgument *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtGui/qpixmap.h>

//  QIconEngine::ScaledPixmapArgument::ScaledPixmapArgument()
extern "C" Q_DECL_EXPORT
QIconEngine::ScaledPixmapArgument *ritual_ZN11QIconEngine20ScaledPixmapArgumentC1Ev() {
  return new QIconEngine::ScaledPixmapArgument();
}

//  QIconEngine::ScaledPixmapArgument::ScaledPixmapArgument(const
//      QIconEngine::ScaledPixmapArgument &other)
extern "C" Q_DECL_EXPORT
QIconEngine::ScaledPixmapArgument *ritual_ZN11QIconEngine20ScaledPixmapArgumentC1ERKS0_(
    const QIconEngine::ScaledPixmapArgument *other) {
  return new QIconEngine::ScaledPixmapArgument(*other);
}

//  reads the data member QSize QIconEngine::ScaledPixmapArgument::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_11QIconEngine20ScaledPixmapArgument4size(
    QIconEngine::ScaledPixmapArgument *self) {
  return &self->size;
}

//  writes the data member QSize QIconEngine::ScaledPixmapArgument::size
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconEngine20ScaledPixmapArgument4size(
    QIconEngine::ScaledPixmapArgument *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member QIcon::Mode QIconEngine::ScaledPixmapArgument::mode
extern "C" Q_DECL_EXPORT
QIcon::Mode ritual_get_11QIconEngine20ScaledPixmapArgument4mode(
    QIconEngine::ScaledPixmapArgument *self) {
  return self->mode;
}

//  writes the data member QIcon::Mode
//      QIconEngine::ScaledPixmapArgument::mode
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconEngine20ScaledPixmapArgument4mode(
    QIconEngine::ScaledPixmapArgument *self,
    QIcon::Mode value) {
  self->mode = value;
}

//  reads the data member QIcon::State
//      QIconEngine::ScaledPixmapArgument::state
extern "C" Q_DECL_EXPORT
QIcon::State ritual_get_11QIconEngine20ScaledPixmapArgument5state(
    QIconEngine::ScaledPixmapArgument *self) {
  return self->state;
}

//  writes the data member QIcon::State
//      QIconEngine::ScaledPixmapArgument::state
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconEngine20ScaledPixmapArgument5state(
    QIconEngine::ScaledPixmapArgument *self,
    QIcon::State value) {
  self->state = value;
}

//  reads the data member qreal QIconEngine::ScaledPixmapArgument::scale
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QIconEngine20ScaledPixmapArgument5scale(
    QIconEngine::ScaledPixmapArgument *self) {
  return self->scale;
}

//  writes the data member qreal QIconEngine::ScaledPixmapArgument::scale
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconEngine20ScaledPixmapArgument5scale(
    QIconEngine::ScaledPixmapArgument *self,
    qreal value) {
  self->scale = value;
}

//  reads the data member QPixmap QIconEngine::ScaledPixmapArgument::pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_11QIconEngine20ScaledPixmapArgument6pixmap(
    QIconEngine::ScaledPixmapArgument *self) {
  return &self->pixmap;
}

//  writes the data member QPixmap QIconEngine::ScaledPixmapArgument::pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconEngine20ScaledPixmapArgument6pixmap(
    QIconEngine::ScaledPixmapArgument *self,
    const QPixmap *value) {
  self->pixmap = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QIconEngine::ScaledPixmapArgument, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIconEngine_ScaledPixmapArgument() {
  return new QMetaType(QMetaType::fromType<QIconEngine::ScaledPixmapArgument>());
}
