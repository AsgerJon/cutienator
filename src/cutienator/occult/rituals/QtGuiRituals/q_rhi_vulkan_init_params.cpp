//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi_platform.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QByteArrayList QRhiVulkanInitParams::preferredInstanceExtensions()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN20QRhiVulkanInitParams27preferredInstanceExtensionsEv() {
  return new QList<QByteArray>(
      QRhiVulkanInitParams::preferredInstanceExtensions());
}

//  QByteArrayList
//      QRhiVulkanInitParams::preferredExtensionsForImportedDevice()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN20QRhiVulkanInitParams36preferredExtensionsForImportedDeviceEv() {
  return new QList<QByteArray>(
      QRhiVulkanInitParams::preferredExtensionsForImportedDevice());
}

//  QRhiVulkanInitParams::~QRhiVulkanInitParams()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRhiVulkanInitParamsD1Ev(QRhiVulkanInitParams *self) {
  delete self;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  QRhiVulkanInitParams::QRhiVulkanInitParams()
extern "C" Q_DECL_EXPORT
QRhiVulkanInitParams *ritual_ZN20QRhiVulkanInitParamsC1Ev() {
  return new QRhiVulkanInitParams();
}

//  QRhiVulkanInitParams::QRhiVulkanInitParams(const QRhiVulkanInitParams
//      &other)
extern "C" Q_DECL_EXPORT
QRhiVulkanInitParams *ritual_ZN20QRhiVulkanInitParamsC1ERKS_(
    const QRhiVulkanInitParams *other) {
  return new QRhiVulkanInitParams(*other);
}

//  reads the data member QVulkanInstance * QRhiVulkanInitParams::inst
extern "C" Q_DECL_EXPORT
QVulkanInstance *ritual_get_20QRhiVulkanInitParams4inst(
    QRhiVulkanInitParams *self) {
  return self->inst;
}

//  writes the data member QVulkanInstance * QRhiVulkanInitParams::inst
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiVulkanInitParams4inst(
    QRhiVulkanInitParams *self,
    QVulkanInstance *value) {
  self->inst = value;
}

//  reads the data member QWindow * QRhiVulkanInitParams::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_20QRhiVulkanInitParams6window(
    QRhiVulkanInitParams *self) {
  return self->window;
}

//  writes the data member QWindow * QRhiVulkanInitParams::window
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiVulkanInitParams6window(
    QRhiVulkanInitParams *self,
    QWindow *value) {
  self->window = value;
}

//  reads the data member QByteArrayList
//      QRhiVulkanInitParams::deviceExtensions
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_20QRhiVulkanInitParams16deviceExtensions(
    QRhiVulkanInitParams *self) {
  return &self->deviceExtensions;
}

//  writes the data member QByteArrayList
//      QRhiVulkanInitParams::deviceExtensions
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiVulkanInitParams16deviceExtensions(
    QRhiVulkanInitParams *self,
    const QList<QByteArray> *value) {
  self->deviceExtensions = *value;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  the QMetaType of QRhiVulkanInitParams, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVulkanInitParams() {
  return new QMetaType(QMetaType::fromType<QRhiVulkanInitParams>());
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
