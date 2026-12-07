//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qvulkandefaultinstance_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qvulkandefaultinstance_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Flags QVulkanDefaultInstance::flags()
extern "C" Q_DECL_EXPORT
int ritual_ZN22QVulkanDefaultInstance5flagsEv() {
  return static_cast<int>(QVulkanDefaultInstance::flags().toInt());
}

//  void QVulkanDefaultInstance::setFlag(Flag flag, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QVulkanDefaultInstance7setFlagENS_4FlagEb(
    QVulkanDefaultInstance::Flag flag,
    bool on) {
  QVulkanDefaultInstance::setFlag(flag, on);
}

//  bool QVulkanDefaultInstance::hasInstance()
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QVulkanDefaultInstance11hasInstanceEv() {
  return QVulkanDefaultInstance::hasInstance();
}

//  QVulkanInstance *QVulkanDefaultInstance::instance()
extern "C" Q_DECL_EXPORT
QVulkanInstance *ritual_ZN22QVulkanDefaultInstance8instanceEv() {
  return QVulkanDefaultInstance::instance();
}

//  void QVulkanDefaultInstance::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QVulkanDefaultInstance7cleanupEv() {
  QVulkanDefaultInstance::cleanup();
}

//  QVulkanDefaultInstance::~QVulkanDefaultInstance()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QVulkanDefaultInstanceD1Ev(QVulkanDefaultInstance *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan)

//  QVulkanDefaultInstance::QVulkanDefaultInstance()
extern "C" Q_DECL_EXPORT
QVulkanDefaultInstance *ritual_ZN22QVulkanDefaultInstanceC1Ev() {
  return new QVulkanDefaultInstance();
}

//  QVulkanDefaultInstance::QVulkanDefaultInstance(const
//      QVulkanDefaultInstance &other)
extern "C" Q_DECL_EXPORT
QVulkanDefaultInstance *ritual_ZN22QVulkanDefaultInstanceC1ERKS_(
    const QVulkanDefaultInstance *other) {
  return new QVulkanDefaultInstance(*other);
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)
#if QT_CONFIG(vulkan)

//  the QMetaType of QVulkanDefaultInstance, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVulkanDefaultInstance() {
  return new QMetaType(QMetaType::fromType<QVulkanDefaultInstance>());
}

#endif  // QT_CONFIG(vulkan)
#endif  // QT_CONFIG(vulkan)
