//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qvulkaninstance.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
#if __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#include <QtGui/QtGui>
#include <QtGui/qvulkaninstance.h>

//  QVulkanExtension::~QVulkanExtension()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVulkanExtensionD1Ev(QVulkanExtension *self) {
  delete self;
}

#endif  // __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
#if __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#include <QtCore/qbytearray.h>

//  QVulkanExtension::QVulkanExtension()
extern "C" Q_DECL_EXPORT
QVulkanExtension *ritual_ZN16QVulkanExtensionC1Ev() {
  return new QVulkanExtension();
}

//  QVulkanExtension::QVulkanExtension(const QVulkanExtension &other)
extern "C" Q_DECL_EXPORT
QVulkanExtension *ritual_ZN16QVulkanExtensionC1ERKS_(
    const QVulkanExtension *other) {
  return new QVulkanExtension(*other);
}

//  reads the data member QByteArray QVulkanExtension::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QVulkanExtension4name(QVulkanExtension *self) {
  return &self->name;
}

//  writes the data member QByteArray QVulkanExtension::name
extern "C" Q_DECL_EXPORT
void ritual_set_16QVulkanExtension4name(
    QVulkanExtension *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member uint32_t QVulkanExtension::version
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_16QVulkanExtension7version(QVulkanExtension *self) {
  return self->version;
}

//  writes the data member uint32_t QVulkanExtension::version
extern "C" Q_DECL_EXPORT
void ritual_set_16QVulkanExtension7version(
    QVulkanExtension *self,
    uint32_t value) {
  self->version = value;
}

#endif  // __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan) || defined(Q_QDOC)
#if __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)

//  the QMetaType of QVulkanExtension, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVulkanExtension() {
  return new QMetaType(QMetaType::fromType<QVulkanExtension>());
}

#endif  // __has_include(<vulkan/vulkan.h>) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)
