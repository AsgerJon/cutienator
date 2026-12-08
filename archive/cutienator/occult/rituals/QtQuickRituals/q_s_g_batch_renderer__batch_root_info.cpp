//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::BatchRootInfo::BatchRootInfo()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::BatchRootInfo *ritual_ZN16QSGBatchRenderer13BatchRootInfoC1Ev() {
  return new QSGBatchRenderer::BatchRootInfo();
}

//  QSGBatchRenderer::BatchRootInfo::~BatchRootInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer13BatchRootInfoD1Ev(
    QSGBatchRenderer::BatchRootInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::BatchRootInfo::BatchRootInfo(const
//      QSGBatchRenderer::BatchRootInfo &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::BatchRootInfo *ritual_ZN16QSGBatchRenderer13BatchRootInfoC1ERKS0_(
    const QSGBatchRenderer::BatchRootInfo *other) {
  return new QSGBatchRenderer::BatchRootInfo(*other);
}

//  reads the data member Node * QSGBatchRenderer::BatchRootInfo::parentRoot
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Node *ritual_get_16QSGBatchRenderer13BatchRootInfo10parentRoot(
    QSGBatchRenderer::BatchRootInfo *self) {
  return self->parentRoot;
}

//  writes the data member Node * QSGBatchRenderer::BatchRootInfo::parentRoot
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13BatchRootInfo10parentRoot(
    QSGBatchRenderer::BatchRootInfo *self,
    QSGBatchRenderer::Node *value) {
  self->parentRoot = value;
}

//  reads the data member int QSGBatchRenderer::BatchRootInfo::lastOrder
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer13BatchRootInfo9lastOrder(
    QSGBatchRenderer::BatchRootInfo *self) {
  return self->lastOrder;
}

//  writes the data member int QSGBatchRenderer::BatchRootInfo::lastOrder
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13BatchRootInfo9lastOrder(
    QSGBatchRenderer::BatchRootInfo *self,
    int value) {
  self->lastOrder = value;
}

//  reads the data member int QSGBatchRenderer::BatchRootInfo::firstOrder
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer13BatchRootInfo10firstOrder(
    QSGBatchRenderer::BatchRootInfo *self) {
  return self->firstOrder;
}

//  writes the data member int QSGBatchRenderer::BatchRootInfo::firstOrder
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13BatchRootInfo10firstOrder(
    QSGBatchRenderer::BatchRootInfo *self,
    int value) {
  self->firstOrder = value;
}

//  reads the data member int
//      QSGBatchRenderer::BatchRootInfo::availableOrders
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer13BatchRootInfo15availableOrders(
    QSGBatchRenderer::BatchRootInfo *self) {
  return self->availableOrders;
}

//  writes the data member int
//      QSGBatchRenderer::BatchRootInfo::availableOrders
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13BatchRootInfo15availableOrders(
    QSGBatchRenderer::BatchRootInfo *self,
    int value) {
  self->availableOrders = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  reads the data member QSet<Node *>
//      QSGBatchRenderer::BatchRootInfo::subRoots
extern "C" Q_DECL_EXPORT
QSet<QSGBatchRenderer::Node *> *ritual_get_16QSGBatchRenderer13BatchRootInfo8subRoots(
    QSGBatchRenderer::BatchRootInfo *self) {
  return &self->subRoots;
}

//  writes the data member QSet<Node *>
//      QSGBatchRenderer::BatchRootInfo::subRoots
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer13BatchRootInfo8subRoots(
    QSGBatchRenderer::BatchRootInfo *self,
    const QSet<QSGBatchRenderer::Node *> *value) {
  self->subRoots = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::BatchRootInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_BatchRootInfo() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::BatchRootInfo>());
}
