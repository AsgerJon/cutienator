//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiRenderTargetAttachmentTracker::~QRhiRenderTargetAttachmentTracker()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QRhiRenderTargetAttachmentTrackerD1Ev(
    QRhiRenderTargetAttachmentTracker *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiRenderTargetAttachmentTracker::QRhiRenderTargetAttachmentTracker()
extern "C" Q_DECL_EXPORT
QRhiRenderTargetAttachmentTracker *ritual_ZN33QRhiRenderTargetAttachmentTrackerC1Ev() {
  return new QRhiRenderTargetAttachmentTracker();
}

//  QRhiRenderTargetAttachmentTracker::QRhiRenderTargetAttachmentTracker(cons
//      t QRhiRenderTargetAttachmentTracker &other)
extern "C" Q_DECL_EXPORT
QRhiRenderTargetAttachmentTracker *ritual_ZN33QRhiRenderTargetAttachmentTrackerC1ERKS_(
    const QRhiRenderTargetAttachmentTracker *other) {
  return new QRhiRenderTargetAttachmentTracker(*other);
}
