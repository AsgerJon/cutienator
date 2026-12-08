//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpopup_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickpopup_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Only a class built on QQuickPopupTransitionManager may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickPopupTransitionManager : QQuickPopupTransitionManager {
  using QQuickPopupTransitionManager::finished;
};

//  QQuickPopupTransitionManager::QQuickPopupTransitionManager(QQuickPopupPri
//      vate *popup)
extern "C" Q_DECL_EXPORT
QQuickPopupTransitionManager *ritual_ZN28QQuickPopupTransitionManagerC1EP18QQuickPopupPrivate(
    QQuickPopupPrivate *popup) {
  return new QQuickPopupTransitionManager(popup);
}

//  void QQuickPopupTransitionManager::transitionEnter()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickPopupTransitionManager15transitionEnterEv(
    QQuickPopupTransitionManager *self) {
  self->transitionEnter();
}

//  void QQuickPopupTransitionManager::transitionExit()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickPopupTransitionManager14transitionExitEv(
    QQuickPopupTransitionManager *self) {
  self->transitionExit();
}

//  void QQuickPopupTransitionManager::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickPopupTransitionManager8finishedEv(
    QQuickPopupTransitionManager *self) {
  self->finished();
}

//  void QQuickPopupTransitionManager::finished()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28QQuickPopupTransitionManager8finishedEv(
    QQuickPopupTransitionManager *self) {
  static_cast<OwnQQuickPopupTransitionManager *>(self)->OwnQQuickPopupTransitionManager::finished();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickPopupPrivate *
//      QQuickPopupTransitionManager::popup
extern "C" Q_DECL_EXPORT
QQuickPopupPrivate *ritual_get_28QQuickPopupTransitionManager5popup(
    QQuickPopupTransitionManager *self) {
  return self->popup;
}

//  writes the data member QQuickPopupPrivate *
//      QQuickPopupTransitionManager::popup
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickPopupTransitionManager5popup(
    QQuickPopupTransitionManager *self,
    QQuickPopupPrivate *value) {
  self->popup = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickPopupTransitionManager, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPopupTransitionManager() {
  return new QMetaType(QMetaType::fromType<QQuickPopupTransitionManager>());
}
