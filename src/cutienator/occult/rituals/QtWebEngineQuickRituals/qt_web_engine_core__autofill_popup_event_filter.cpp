//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/ui_delegates_manager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/ui_delegates_manager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const QMetaObject
//      *QtWebEngineCore::AutofillPopupEventFilter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QtWebEngineCore24AutofillPopupEventFilter10metaObjectEv(
    const QtWebEngineCore::AutofillPopupEventFilter *self) {
  return self->metaObject();
}

//  void *QtWebEngineCore::AutofillPopupEventFilter::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QtWebEngineCore24AutofillPopupEventFilter11qt_metacastEPKc(
    QtWebEngineCore::AutofillPopupEventFilter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      QtWebEngineCore::AutofillPopupEventFilter::qt_metacall(QMetaObject::C
//      all a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QtWebEngineCore24AutofillPopupEventFilter11qt_metacallEN11QMetaObject4CallEiPPv(
    QtWebEngineCore::AutofillPopupEventFilter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  bool QtWebEngineCore::AutofillPopupEventFilter::eventFilter(QObject
//      *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QtWebEngineCore24AutofillPopupEventFilter11eventFilterEP7QObjectP6QEvent(
    QtWebEngineCore::AutofillPopupEventFilter *self,
    QObject *object,
    QEvent *event) {
  return self->eventFilter(object, event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QtWebEngineCore::AutofillPopupController *
//      QtWebEngineCore::AutofillPopupEventFilter::m_controller
extern "C" Q_DECL_EXPORT
QtWebEngineCore::AutofillPopupController *ritual_get_15QtWebEngineCore24AutofillPopupEventFilter12m_controller(
    QtWebEngineCore::AutofillPopupEventFilter *self) {
  return self->m_controller;
}

//  writes the data member QtWebEngineCore::AutofillPopupController *
//      QtWebEngineCore::AutofillPopupEventFilter::m_controller
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore24AutofillPopupEventFilter12m_controller(
    QtWebEngineCore::AutofillPopupEventFilter *self,
    QtWebEngineCore::AutofillPopupController *value) {
  self->m_controller = value;
}

//  reads the data member UIDelegatesManager *
//      QtWebEngineCore::AutofillPopupEventFilter::m_manager
extern "C" Q_DECL_EXPORT
QtWebEngineCore::UIDelegatesManager *ritual_get_15QtWebEngineCore24AutofillPopupEventFilter9m_manager(
    QtWebEngineCore::AutofillPopupEventFilter *self) {
  return self->m_manager;
}

//  writes the data member UIDelegatesManager *
//      QtWebEngineCore::AutofillPopupEventFilter::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_15QtWebEngineCore24AutofillPopupEventFilter9m_manager(
    QtWebEngineCore::AutofillPopupEventFilter *self,
    QtWebEngineCore::UIDelegatesManager *value) {
  self->m_manager = value;
}
