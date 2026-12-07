//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickwindow.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qquickwindow.h>

//  QQuickWindow::GraphicsStateInfo::~GraphicsStateInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow17GraphicsStateInfoD1Ev(
    QQuickWindow::GraphicsStateInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickWindow::GraphicsStateInfo::GraphicsStateInfo()
extern "C" Q_DECL_EXPORT
QQuickWindow::GraphicsStateInfo *ritual_ZN12QQuickWindow17GraphicsStateInfoC1Ev() {
  return new QQuickWindow::GraphicsStateInfo();
}

//  QQuickWindow::GraphicsStateInfo::GraphicsStateInfo(const
//      QQuickWindow::GraphicsStateInfo &other)
extern "C" Q_DECL_EXPORT
QQuickWindow::GraphicsStateInfo *ritual_ZN12QQuickWindow17GraphicsStateInfoC1ERKS0_(
    const QQuickWindow::GraphicsStateInfo *other) {
  return new QQuickWindow::GraphicsStateInfo(*other);
}

//  reads the data member int
//      QQuickWindow::GraphicsStateInfo::currentFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_12QQuickWindow17GraphicsStateInfo16currentFrameSlot(
    QQuickWindow::GraphicsStateInfo *self) {
  return self->currentFrameSlot;
}

//  writes the data member int
//      QQuickWindow::GraphicsStateInfo::currentFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_12QQuickWindow17GraphicsStateInfo16currentFrameSlot(
    QQuickWindow::GraphicsStateInfo *self,
    int value) {
  self->currentFrameSlot = value;
}

//  reads the data member int QQuickWindow::GraphicsStateInfo::framesInFlight
extern "C" Q_DECL_EXPORT
int ritual_get_12QQuickWindow17GraphicsStateInfo14framesInFlight(
    QQuickWindow::GraphicsStateInfo *self) {
  return self->framesInFlight;
}

//  writes the data member int
//      QQuickWindow::GraphicsStateInfo::framesInFlight
extern "C" Q_DECL_EXPORT
void ritual_set_12QQuickWindow17GraphicsStateInfo14framesInFlight(
    QQuickWindow::GraphicsStateInfo *self,
    int value) {
  self->framesInFlight = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickWindow::GraphicsStateInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickWindow_GraphicsStateInfo() {
  return new QMetaType(QMetaType::fromType<QQuickWindow::GraphicsStateInfo>());
}
