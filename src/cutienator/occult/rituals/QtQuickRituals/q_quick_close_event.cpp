//  Written by hand on 2026-12-15, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickCloseEvent in
//  QtQuick/private/qquickevents_p_p.h and hands its objects to a program by
//  the public signal QQuickWindow::closing: an eldritch class. Each ritual
//  is on a public function of the class alone, both written in the header.
//  Nothing here names the method list or the constructor of the class,
//  which Qt's library offers to Qt itself alone.
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickevents_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QQuickCloseEvent::isAccepted()
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_close_event_is_accepted(QQuickCloseEvent *self) {
  return self->isAccepted();
}

//  void QQuickCloseEvent::setAccepted(bool accepted)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_close_event_set_accepted(
    QQuickCloseEvent *self,
    bool accepted) {
  self->setAccepted(accepted);
}
