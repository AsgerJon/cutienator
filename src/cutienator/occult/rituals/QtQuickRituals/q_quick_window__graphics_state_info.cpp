//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickwindow.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qquickwindow.h>
#include <QtCore/qmetatype.h>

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

//  QQuickWindow::GraphicsStateInfo::~GraphicsStateInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQuickWindow17GraphicsStateInfoD1Ev(
    QQuickWindow::GraphicsStateInfo *self) {
  delete self;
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

//  the QMetaType of QQuickWindow::GraphicsStateInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickWindow_GraphicsStateInfo() {
  return new QMetaType(QMetaType::fromType<QQuickWindow::GraphicsStateInfo>());
}
