//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwidgetrepaintmanager_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: added by hand, instances of templates of
//  the class: 2. Edited by hand on 2026-11-30: for Windows, Qt's templates
//  markDirty and invalidateBackingStore, the helpers widgetRectFor and the
//  logging category lcWidgetPainting are taken from
//  qwidgetrepaintmanager.cpp and qwidget.cpp (see the block after the
//  includes): Qt's library there exports neither the instances it makes of
//  the templates nor the category. Kept as it is when the generator runs
//  again.
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwidgetrepaintmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qregion.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtWidgets/qwidget.h>
#include <QtCore/qlist.h>

#if defined(Q_OS_WIN)
//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.
//  Taken for Windows only: Qt's library for Windows does not export the
//  instances of these templates Qt makes for itself ('template void
//  ...' in qwidgetrepaintmanager.cpp), nor 'lcWidgetPainting'; the
//  other systems offer them.

//  from src/widgets/kernel/qwidget.cpp, line 83, taken by hand
inline Q_LOGGING_CATEGORY(lcWidgetPainting, "qt.widgets.painting", QtWarningMsg);

//  from src/widgets/kernel/qwidgetrepaintmanager.cpp, line 152, taken by hand
static inline QRect widgetRectFor(QWidget *, const QRect &r) { return r; }
static inline QRect widgetRectFor(QWidget *widget, const QRegion &) { return widget->rect(); }

//  from src/widgets/kernel/qwidgetrepaintmanager.cpp, line 167, taken by hand
template <class T>
void QWidgetRepaintManager::markDirty(const T &r, QWidget *widget, UpdateTime updateTime, BufferState bufferState)
{
    qCInfo(lcWidgetPainting) << "Marking" << r << "of" << widget << "dirty"
        << "with" << updateTime;

    Q_ASSERT(tlw->d_func()->extra);
    Q_ASSERT(tlw->d_func()->extra->topextra);
    Q_ASSERT(widget->isVisible() && widget->updatesEnabled());
    Q_ASSERT(widget->window() == tlw);
    Q_ASSERT(!r.isEmpty());

#if QT_CONFIG(graphicseffect)
    widget->d_func()->invalidateGraphicsEffectsRecursively();
#endif

    QRect widgetRect = widgetRectFor(widget, r);

    // ---------------------------------------------------------------------------

    if (widget->d_func()->shouldPaintOnScreen()) {
        if (widget->d_func()->dirty.isEmpty()) {
            widget->d_func()->dirty = r;
            sendUpdateRequest(widget, updateTime);
            return;
        } else if (qt_region_strictContains(widget->d_func()->dirty, widgetRect)) {
            if (updateTime == UpdateNow)
                sendUpdateRequest(widget, updateTime);
            return; // Already dirty
        }

        const bool eventAlreadyPosted = !widget->d_func()->dirty.isEmpty();
        widget->d_func()->dirty += r;
        if (!eventAlreadyPosted || updateTime == UpdateNow)
            sendUpdateRequest(widget, updateTime);
        return;
    }

    // ---------------------------------------------------------------------------

    if (QWidgetPrivate::get(widget)->renderToTexture) {
        if (!widget->d_func()->inDirtyList)
            addDirtyRenderToTextureWidget(widget);
        if (!updateRequestSent || updateTime == UpdateNow)
            sendUpdateRequest(tlw, updateTime);
        return;
    }

    // ---------------------------------------------------------------------------

    QRect effectiveWidgetRect = widget->d_func()->effectiveRectFor(widgetRect);
    const QPoint offset = widget->mapTo(tlw, QPoint());
    QRect translatedRect = effectiveWidgetRect.translated(offset);
#if QT_CONFIG(graphicseffect)
    // Graphics effects may exceed window size, clamp
    translatedRect = translatedRect.intersected(QRect(QPoint(), tlw->size()));
#endif
    if (qt_region_strictContains(dirty, translatedRect)) {
        if (updateTime == UpdateNow)
            sendUpdateRequest(tlw, updateTime);
        return; // Already dirty
    }

    // ---------------------------------------------------------------------------

    if (bufferState == BufferInvalid) {
        const bool eventAlreadyPosted = !dirty.isEmpty() || updateRequestSent;
#if QT_CONFIG(graphicseffect)
        if (widget->d_func()->graphicsEffect)
            dirty += widget->d_func()->effectiveRectFor(r).translated(offset);
        else
#endif
            dirty += r.translated(offset);

        if (!eventAlreadyPosted || updateTime == UpdateNow)
            sendUpdateRequest(tlw, updateTime);
        return;
    }

    // ---------------------------------------------------------------------------

    if (dirtyWidgets.isEmpty()) {
        addDirtyWidget(widget, r);
        sendUpdateRequest(tlw, updateTime);
        return;
    }

    // ---------------------------------------------------------------------------

    if (widget->d_func()->inDirtyList) {
        if (!qt_region_strictContains(widget->d_func()->dirty, effectiveWidgetRect)) {
#if QT_CONFIG(graphicseffect)
            if (widget->d_func()->graphicsEffect)
                widget->d_func()->dirty += widget->d_func()->effectiveRectFor(r);
            else
#endif
                widget->d_func()->dirty += r;
        }
    } else {
        addDirtyWidget(widget, r);
    }

    // ---------------------------------------------------------------------------

    if (updateTime == UpdateNow)
        sendUpdateRequest(tlw, updateTime);
}
//  -----------------------------------------------------------------------
#endif  // defined(Q_OS_WIN)

//  QWidgetRepaintManager::QWidgetRepaintManager(QWidget *t)
extern "C" Q_DECL_EXPORT
QWidgetRepaintManager *ritual_ZN21QWidgetRepaintManagerC1EP7QWidget(
    QWidget *t) {
  return new QWidgetRepaintManager(t);
}

//  QWidgetRepaintManager::~QWidgetRepaintManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManagerD1Ev(QWidgetRepaintManager *self) {
  delete self;
}

//  QBackingStore *QWidgetRepaintManager::backingStore() const
extern "C" Q_DECL_EXPORT
QBackingStore *ritual_ZNK21QWidgetRepaintManager12backingStoreEv(
    const QWidgetRepaintManager *self) {
  return self->backingStore();
}

//  void QWidgetRepaintManager::setBackingStore(QBackingStore *backingStore)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager15setBackingStoreEP13QBackingStore(
    QWidgetRepaintManager *self,
    QBackingStore *backingStore) {
  self->setBackingStore(backingStore);
}

//  void QWidgetRepaintManager::removeDirtyWidget(QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager17removeDirtyWidgetEP7QWidget(
    QWidgetRepaintManager *self,
    QWidget *w) {
  self->removeDirtyWidget(w);
}

//  void QWidgetRepaintManager::sync(QWidget *exposedWidget, const QRegion
//      &exposedRegion)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager4syncEP7QWidgetRK7QRegion(
    QWidgetRepaintManager *self,
    QWidget *exposedWidget,
    const QRegion *exposedRegion) {
  self->sync(exposedWidget, *exposedRegion);
}

//  void QWidgetRepaintManager::sync()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager4syncEv(QWidgetRepaintManager *self) {
  self->sync();
}

//  void QWidgetRepaintManager::markNeedsFlush(QWidget *widget, const QRegion
//      &region, const QPoint &topLevelOffset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager14markNeedsFlushEP7QWidgetRK7QRegionRK6QPoint(
    QWidgetRepaintManager *self,
    QWidget *widget,
    const QRegion *region,
    const QPoint *topLevelOffset) {
  self->markNeedsFlush(widget, *region, *topLevelOffset);
}

//  void QWidgetRepaintManager::addStaticWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager15addStaticWidgetEP7QWidget(
    QWidgetRepaintManager *self,
    QWidget *widget) {
  self->addStaticWidget(widget);
}

//  void QWidgetRepaintManager::moveStaticWidgets(QWidget *reparented)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager17moveStaticWidgetsEP7QWidget(
    QWidgetRepaintManager *self,
    QWidget *reparented) {
  self->moveStaticWidgets(reparented);
}

//  void QWidgetRepaintManager::removeStaticWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager18removeStaticWidgetEP7QWidget(
    QWidgetRepaintManager *self,
    QWidget *widget) {
  self->removeStaticWidget(widget);
}

//  QRegion QWidgetRepaintManager::staticContents(QWidget *widget, const
//      QRect &withinClipRect) const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK21QWidgetRepaintManager14staticContentsEP7QWidgetRK5QRect(
    const QWidgetRepaintManager *self,
    QWidget *widget,
    const QRect *withinClipRect) {
  return new QRegion(self->staticContents(widget, *withinClipRect));
}

//  QRegion QWidgetRepaintManager::dirtyRegion() const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK21QWidgetRepaintManager11dirtyRegionEv(
    const QWidgetRepaintManager *self) {
  return new QRegion(self->dirtyRegion());
}

//  QList<QWidget *> QWidgetRepaintManager::dirtyWidgetList() const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK21QWidgetRepaintManager15dirtyWidgetListEv(
    const QWidgetRepaintManager *self) {
  return new QList<QWidget *>(self->dirtyWidgetList());
}

//  bool QWidgetRepaintManager::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QWidgetRepaintManager7isDirtyEv(
    const QWidgetRepaintManager *self) {
  return self->isDirty();
}

//  bool QWidgetRepaintManager::bltRect(const QRect &rect, int dx, int dy,
//      QWidget *widget)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QWidgetRepaintManager7bltRectERK5QRectiiP7QWidget(
    QWidgetRepaintManager *self,
    const QRect *rect,
    int dx,
    int dy,
    QWidget *widget) {
  return self->bltRect(*rect, dx, dy, widget);
}

//  void QWidgetRepaintManager::updateLists(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager11updateListsEP7QWidget(
    QWidgetRepaintManager *self,
    QWidget *widget) {
  self->updateLists(widget);
}

//  void QWidgetRepaintManager::addDirtyWidget(QWidget *widget, const QRegion
//      &rgn)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager14addDirtyWidgetEP7QWidgetRK7QRegion(
    QWidgetRepaintManager *self,
    QWidget *widget,
    const QRegion *rgn) {
  self->addDirtyWidget(widget, *rgn);
}

//  void QWidgetRepaintManager::resetWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager11resetWidgetEP7QWidget(
    QWidgetRepaintManager *self,
    QWidget *widget) {
  self->resetWidget(widget);
}

//  void QWidgetRepaintManager::addDirtyRenderToTextureWidget(QWidget
//      *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager29addDirtyRenderToTextureWidgetEP7QWidget(
    QWidgetRepaintManager *self,
    QWidget *widget) {
  self->addDirtyRenderToTextureWidget(widget);
}

//  void QWidgetRepaintManager::sendUpdateRequest(QWidget *widget, UpdateTime
//      updateTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager17sendUpdateRequestEP7QWidgetNS_10UpdateTimeE(
    QWidgetRepaintManager *self,
    QWidget *widget,
    QWidgetRepaintManager::UpdateTime updateTime) {
  self->sendUpdateRequest(widget, updateTime);
}

//  bool QWidgetRepaintManager::syncAllowed()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QWidgetRepaintManager11syncAllowedEv(
    QWidgetRepaintManager *self) {
  return self->syncAllowed();
}

//  void QWidgetRepaintManager::paintAndFlush()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager13paintAndFlushEv(
    QWidgetRepaintManager *self) {
  self->paintAndFlush();
}

//  void QWidgetRepaintManager::markNeedsFlush(QWidget *widget, const QRegion
//      &region)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager14markNeedsFlushEP7QWidgetRK7QRegion(
    QWidgetRepaintManager *self,
    QWidget *widget,
    const QRegion *region) {
  self->markNeedsFlush(widget, *region);
}

//  void QWidgetRepaintManager::flush()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager5flushEv(QWidgetRepaintManager *self) {
  self->flush();
}

//  void QWidgetRepaintManager::flush(QWidget *widget, const QRegion &region,
//      QPlatformTextureList *widgetTextures)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager5flushEP7QWidgetRK7QRegionP20QPlatformTextureList(
    QWidgetRepaintManager *self,
    QWidget *widget,
    const QRegion *region,
    QPlatformTextureList *widgetTextures) {
  self->flush(widget, *region, widgetTextures);
}

//  bool QWidgetRepaintManager::hasStaticContents() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QWidgetRepaintManager17hasStaticContentsEv(
    const QWidgetRepaintManager *self) {
  return self->hasStaticContents();
}

//  void QWidgetRepaintManager::updateStaticContentsSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager24updateStaticContentsSizeEv(
    QWidgetRepaintManager *self) {
  self->updateStaticContentsSize();
}

//  void QWidgetRepaintManager::markDirty<QRect>(const QRect &r,
//      QWidget *widget, UpdateTime updateTime, BufferState bufferState)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager9markDirtyI5QRectEEvRKT_P7QWidgetNS_10UpdateTimeENS_11BufferStateE(
    QWidgetRepaintManager *self,
    const QRect *r,
    QWidget *widget,
    int updateTime,
    int bufferState) {
  self->markDirty<QRect>(
      *r,
      widget,
      static_cast<QWidgetRepaintManager::UpdateTime>(updateTime),
      static_cast<QWidgetRepaintManager::BufferState>(bufferState));
}

//  void QWidgetRepaintManager::markDirty<QRegion>(const QRegion &r,
//      QWidget *widget, UpdateTime updateTime, BufferState bufferState)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetRepaintManager9markDirtyI7QRegionEEvRKT_P7QWidgetNS_10UpdateTimeENS_11BufferStateE(
    QWidgetRepaintManager *self,
    const QRegion *r,
    QWidget *widget,
    int updateTime,
    int bufferState) {
  self->markDirty<QRegion>(
      *r,
      widget,
      static_cast<QWidgetRepaintManager::UpdateTime>(updateTime),
      static_cast<QWidgetRepaintManager::BufferState>(bufferState));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qelapsedtimer.h>

//  reads the data member QWidget * QWidgetRepaintManager::tlw
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_21QWidgetRepaintManager3tlw(
    QWidgetRepaintManager *self) {
  return self->tlw;
}

//  writes the data member QWidget * QWidgetRepaintManager::tlw
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager3tlw(
    QWidgetRepaintManager *self,
    QWidget *value) {
  self->tlw = value;
}

//  reads the data member QBackingStore * QWidgetRepaintManager::store
extern "C" Q_DECL_EXPORT
QBackingStore *ritual_get_21QWidgetRepaintManager5store(
    QWidgetRepaintManager *self) {
  return self->store;
}

//  writes the data member QBackingStore * QWidgetRepaintManager::store
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager5store(
    QWidgetRepaintManager *self,
    QBackingStore *value) {
  self->store = value;
}

//  reads the data member QRegion QWidgetRepaintManager::dirty
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_21QWidgetRepaintManager5dirty(
    QWidgetRepaintManager *self) {
  return &self->dirty;
}

//  writes the data member QRegion QWidgetRepaintManager::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager5dirty(
    QWidgetRepaintManager *self,
    const QRegion *value) {
  self->dirty = *value;
}

//  reads the data member QList<QWidget *>
//      QWidgetRepaintManager::dirtyWidgets
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_21QWidgetRepaintManager12dirtyWidgets(
    QWidgetRepaintManager *self) {
  return &self->dirtyWidgets;
}

//  writes the data member QList<QWidget *>
//      QWidgetRepaintManager::dirtyWidgets
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager12dirtyWidgets(
    QWidgetRepaintManager *self,
    const QList<QWidget *> *value) {
  self->dirtyWidgets = *value;
}

//  reads the data member QList<QWidget *>
//      QWidgetRepaintManager::dirtyRenderToTextureWidgets
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_21QWidgetRepaintManager27dirtyRenderToTextureWidgets(
    QWidgetRepaintManager *self) {
  return &self->dirtyRenderToTextureWidgets;
}

//  writes the data member QList<QWidget *>
//      QWidgetRepaintManager::dirtyRenderToTextureWidgets
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager27dirtyRenderToTextureWidgets(
    QWidgetRepaintManager *self,
    const QList<QWidget *> *value) {
  self->dirtyRenderToTextureWidgets = *value;
}

//  reads the data member QRegion QWidgetRepaintManager::topLevelNeedsFlush
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_21QWidgetRepaintManager18topLevelNeedsFlush(
    QWidgetRepaintManager *self) {
  return &self->topLevelNeedsFlush;
}

//  writes the data member QRegion QWidgetRepaintManager::topLevelNeedsFlush
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager18topLevelNeedsFlush(
    QWidgetRepaintManager *self,
    const QRegion *value) {
  self->topLevelNeedsFlush = *value;
}

//  reads the data member QList<QWidget *>
//      QWidgetRepaintManager::needsFlushWidgets
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_21QWidgetRepaintManager17needsFlushWidgets(
    QWidgetRepaintManager *self) {
  return &self->needsFlushWidgets;
}

//  writes the data member QList<QWidget *>
//      QWidgetRepaintManager::needsFlushWidgets
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager17needsFlushWidgets(
    QWidgetRepaintManager *self,
    const QList<QWidget *> *value) {
  self->needsFlushWidgets = *value;
}

//  reads the data member QList<QWidget *>
//      QWidgetRepaintManager::staticWidgets
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_21QWidgetRepaintManager13staticWidgets(
    QWidgetRepaintManager *self) {
  return &self->staticWidgets;
}

//  writes the data member QList<QWidget *>
//      QWidgetRepaintManager::staticWidgets
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager13staticWidgets(
    QWidgetRepaintManager *self,
    const QList<QWidget *> *value) {
  self->staticWidgets = *value;
}

//  reads the data member QPlatformTextureListWatcher *
//      QWidgetRepaintManager::textureListWatcher
extern "C" Q_DECL_EXPORT
QPlatformTextureListWatcher *ritual_get_21QWidgetRepaintManager18textureListWatcher(
    QWidgetRepaintManager *self) {
  return self->textureListWatcher;
}

//  writes the data member QPlatformTextureListWatcher *
//      QWidgetRepaintManager::textureListWatcher
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager18textureListWatcher(
    QWidgetRepaintManager *self,
    QPlatformTextureListWatcher *value) {
  self->textureListWatcher = value;
}

//  reads the data member bool QWidgetRepaintManager::updateRequestSent
extern "C" Q_DECL_EXPORT
bool ritual_get_21QWidgetRepaintManager17updateRequestSent(
    QWidgetRepaintManager *self) {
  return self->updateRequestSent;
}

//  writes the data member bool QWidgetRepaintManager::updateRequestSent
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager17updateRequestSent(
    QWidgetRepaintManager *self,
    bool value) {
  self->updateRequestSent = value;
}

//  reads the data member QElapsedTimer QWidgetRepaintManager::perfTime
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_21QWidgetRepaintManager8perfTime(
    QWidgetRepaintManager *self) {
  return &self->perfTime;
}

//  writes the data member QElapsedTimer QWidgetRepaintManager::perfTime
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager8perfTime(
    QWidgetRepaintManager *self,
    const QElapsedTimer *value) {
  self->perfTime = *value;
}

//  reads the data member int QWidgetRepaintManager::perfFrames
extern "C" Q_DECL_EXPORT
int ritual_get_21QWidgetRepaintManager10perfFrames(
    QWidgetRepaintManager *self) {
  return self->perfFrames;
}

//  writes the data member int QWidgetRepaintManager::perfFrames
extern "C" Q_DECL_EXPORT
void ritual_set_21QWidgetRepaintManager10perfFrames(
    QWidgetRepaintManager *self,
    int value) {
  self->perfFrames = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWidgetRepaintManager, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetRepaintManager() {
  return new QMetaType(QMetaType::fromType<QWidgetRepaintManager>());
}

//  the meta-object moc wrote for QWidgetRepaintManager, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWidgetRepaintManager() {
  return &QWidgetRepaintManager::staticMetaObject;
}
