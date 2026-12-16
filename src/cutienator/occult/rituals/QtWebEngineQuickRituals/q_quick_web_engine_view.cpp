//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineView in
//  QtWebEngineQuick/private/qquickwebengineview_p.h. QML makes its objects,
//  and the public function QQuickWebEngineDownloadRequest::view hands one to
//  a program: an eldritch class. What it has is read, set and called by the
//  names its meta object gives, so nothing here needs that header. An
//  argument is told by the name of its type there: a member of an
//  enumerating class of the view goes as its number.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtWebEngineCore/qwebengineframe.h>
#include <QtWebEngineCore/qwebenginenewwindowrequest.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qobject.h>
#include <QtCore/qpoint.h>
#include <QtCore/qpointer.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <QtGui/qguiapplication.h>
#include <QtQml/qjsvalue.h>
#include <QtQuick/qquickitem.h>
#include <QtQuick/qquickwindow.h>

//  Where the object is that a view has in a property, for a comparison
//  alone: it may be gone.
static const void *cuteWebViewHas(const QObject *view, const char *name) {
  const QVariant held = view->property(name);
  if (!held.metaType().flags().testFlag(QMetaType::PointerToQObject))
    return nullptr;
  return *static_cast<void *const *>(held.constData());
}

//  Sets a property of a view to an object, or to none. 'setProperty' of
//  QVariant(QObject *) would have Qt look for the class; here the type is
//  that of the property.
static void cuteWebViewSet(QObject *view, const char *name, QObject *held) {
  const QMetaObject *meta = view->metaObject();
  const QMetaProperty property = meta->property(meta->indexOfProperty(name));
  property.write(view, QVariant(property.metaType(), &held));
}

//  What a view goes on reading after it is gone, in two cases:
//  - Its web channel and the component of its handles: as one goes, while it
//    is whole where 'deleteLater' removes it, the view is given none.
//  - Its profile: Qt takes the page out of the view as the profile goes, and
//    every function of the view then ended the program. So a profile asked
//    to go by 'deleteLater' while a view has it stays until the last of them
//    is gone or has another one.
class CuteWebViewUsers : public QObject {
public:
  QMultiHash<QObject *, QPointer<QObject>> users;
  QList<QPointer<QObject>> seen;
  QList<QPointer<QObject>> waiting;

  void note(QObject *view, QObject *held) {
    if (!held || users.contains(held, QPointer<QObject>(view)))
      return;
    users.insert(held, QPointer<QObject>(view));
    //  A filter installed twice runs once.
    held->installEventFilter(this);
    connect(
        held, &QObject::destroyed, this, &CuteWebViewUsers::forget,
        static_cast<Qt::ConnectionType>(
            Qt::DirectConnection | Qt::UniqueConnection));
  }

  void forget(QObject *gone) {
    const QList<QPointer<QObject>> found = users.values(gone);
    users.remove(gone);
    for (const QPointer<QObject> &view : found)
      for (const char *name : {"touchHandleDelegate", "webChannel"})
        if (view && cuteWebViewHas(view, name) == gone)
          cuteWebViewSet(view, name, nullptr);
  }

  //  Notes a view whose profile a program asked for or set.
  void see(QObject *view) {
    seen.removeAll(QPointer<QObject>());
    if (!seen.contains(QPointer<QObject>(view)))
      seen.append(QPointer<QObject>(view));
  }

  //  The first view found that has the profile, among those noted and the
  //  items of the windows.
  static QObject *findIn(QQuickItem *item, const QObject *profile) {
    if (!item)
      return nullptr;
    if (item->inherits("QQuickWebEngineView") &&
        cuteWebViewHas(item, "profile") == profile)
      return item;
    const QList<QQuickItem *> children = item->childItems();
    for (QQuickItem *child : children)
      if (QObject *found = findIn(child, profile))
        return found;
    return nullptr;
  }

  QObject *viewOf(QObject *profile) const {
    for (const QPointer<QObject> &view : seen)
      if (view && cuteWebViewHas(view, "profile") == profile)
        return view;
    const QList<QWindow *> windows = QGuiApplication::allWindows();
    for (QWindow *window : windows)
      if (QQuickWindow *quick = qobject_cast<QQuickWindow *>(window))
        if (QObject *found = findIn(quick->contentItem(), profile))
          return found;
    return nullptr;
  }

  bool eventFilter(QObject *held, QEvent *event) override {
    if (event->type() != QEvent::DeferredDelete)
      return false;
    forget(held);
    QObject *view = viewOf(held);
    if (!view)
      return false;
    waiting.append(QPointer<QObject>(held));
    connect(
        view, &QObject::destroyed, this, &CuteWebViewUsers::look,
        static_cast<Qt::ConnectionType>(
            Qt::QueuedConnection | Qt::UniqueConnection));
    return true;
  }

  //  Removes each profile that waits and that no view has any more.
  void look() {
    const QList<QPointer<QObject>> asked = waiting;
    waiting.clear();
    for (const QPointer<QObject> &profile : asked) {
      if (!profile)
        continue;
      QEvent again(QEvent::DeferredDelete);
      if (!eventFilter(profile, &again))
        delete profile.data();
    }
  }

  //  Never removed: a profile may go as the program ends.
  static CuteWebViewUsers *all() {
    static CuteWebViewUsers *one = new CuteWebViewUsers();
    return one;
  }
};

//  Has a profile stay while a view has it; q_quick_web_engine_profile.cpp
//  calls this for each one Python makes.
void cuteSpareWebProfile(QObject *profile) {
  profile->installEventFilter(CuteWebViewUsers::all());
}

//  Calls a function of a view by its name.
static void cuteWebViewRun(
    QObject *view, const char *name,
    QGenericArgument first = QGenericArgument(),
    QGenericArgument second = QGenericArgument(),
    QGenericArgument third = QGenericArgument()) {
  QMetaObject::invokeMethod(
      view, name, Qt::DirectConnection, first, second, third);
}

//  One argument: the name of its type, and where it is.
static QGenericArgument cuteGiven(const char *type, const void *where) {
  return QGenericArgument(type, where);
}

//  A copy of the frame a QVariant holds, or of a frame with no page. Qt's
//  QQuickWebEngineFrame is a QWebEngineFrame with nothing more in it, and is
//  copied as what it is.
static void *cuteWebFrameOf(const QVariant &held) {
  return held.metaType().create(held.constData());
}

//  QUrl QQuickWebEngineView::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_cute_quick_web_view_url(const QObject *self) {
  return new QUrl(self->property("url").value<QUrl>());
}

//  QUrl QQuickWebEngineView::icon() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_cute_quick_web_view_icon(const QObject *self) {
  return new QUrl(self->property("icon").value<QUrl>());
}

//  bool QQuickWebEngineView::isLoading() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_web_view_is_loading(const QObject *self) {
  return self->property("loading").toBool();
}

//  int QQuickWebEngineView::loadProgress() const
extern "C" Q_DECL_EXPORT
int ritual_cute_quick_web_view_load_progress(const QObject *self) {
  return self->property("loadProgress").toInt();
}

//  QString QQuickWebEngineView::title() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_quick_web_view_title(const QObject *self) {
  return new QString(self->property("title").value<QString>());
}

//  bool QQuickWebEngineView::canGoBack() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_web_view_can_go_back(const QObject *self) {
  return self->property("canGoBack").toBool();
}

//  bool QQuickWebEngineView::canGoForward() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_web_view_can_go_forward(const QObject *self) {
  return self->property("canGoForward").toBool();
}

//  bool QQuickWebEngineView::isFullScreen() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_web_view_is_full_screen(const QObject *self) {
  return self->property("isFullScreen").toBool();
}

//  qreal QQuickWebEngineView::zoomFactor() const
extern "C" Q_DECL_EXPORT
double ritual_cute_quick_web_view_zoom_factor(const QObject *self) {
  return self->property("zoomFactor").toDouble();
}

//  QQuickWebEngineProfile *QQuickWebEngineView::profile()
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_quick_web_view_profile(QObject *self) {
  CuteWebViewUsers::all()->see(self);
  return self->property("profile").value<QObject *>();
}

//  QQuickWebEngineSettings *QQuickWebEngineView::settings()
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_quick_web_view_settings(const QObject *self) {
  return self->property("settings").value<QObject *>();
}

//  QWebEngineHistory *QQuickWebEngineView::history()
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_quick_web_view_history(const QObject *self) {
  return self->property("history").value<QObject *>();
}

//  QQmlWebChannel *QQuickWebEngineView::webChannel()
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_quick_web_view_web_channel(QObject *self) {
  QObject *held = self->property("webChannel").value<QObject *>();
  CuteWebViewUsers::all()->note(self, held);
  return held;
}

//  QQuickWebEngineScriptCollection *QQuickWebEngineView::userScripts()
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_quick_web_view_user_scripts(const QObject *self) {
  return self->property("userScripts").value<QObject *>();
}

//  bool QQuickWebEngineView::activeFocusOnPress() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_web_view_active_focus_on_press(const QObject *self) {
  return self->property("activeFocusOnPress").toBool();
}

//  QColor QQuickWebEngineView::backgroundColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_cute_quick_web_view_background_color(const QObject *self) {
  return new QColor(self->property("backgroundColor").value<QColor>());
}

//  QSizeF QQuickWebEngineView::contentsSize() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_cute_quick_web_view_contents_size(const QObject *self) {
  return new QSizeF(self->property("contentsSize").value<QSizeF>());
}

//  QPointF QQuickWebEngineView::scrollPosition() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_cute_quick_web_view_scroll_position(const QObject *self) {
  return new QPointF(self->property("scrollPosition").value<QPointF>());
}

//  bool QQuickWebEngineView::isAudioMuted() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_web_view_is_audio_muted(const QObject *self) {
  return self->property("audioMuted").toBool();
}

//  bool QQuickWebEngineView::recentlyAudible() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_web_view_recently_audible(const QObject *self) {
  return self->property("recentlyAudible").toBool();
}

//  uint QQuickWebEngineView::webChannelWorld() const
extern "C" Q_DECL_EXPORT
uint ritual_cute_quick_web_view_web_channel_world(const QObject *self) {
  return self->property("webChannelWorld").toUInt();
}

//  QQuickWebEngineView *QQuickWebEngineView::inspectedView()
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_quick_web_view_inspected_view(const QObject *self) {
  return self->property("inspectedView").value<QObject *>();
}

//  QQuickWebEngineView *QQuickWebEngineView::devToolsView()
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_quick_web_view_dev_tools_view(const QObject *self) {
  return self->property("devToolsView").value<QObject *>();
}

//  QString QQuickWebEngineView::devToolsId() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_quick_web_view_dev_tools_id(const QObject *self) {
  return new QString(self->property("devToolsId").value<QString>());
}

//  QQuickWebEngineView::LifecycleState QQuickWebEngineView::lifecycleState()
//      const
extern "C" Q_DECL_EXPORT
int ritual_cute_quick_web_view_lifecycle_state(const QObject *self) {
  return self->property("lifecycleState").toInt();
}

//  QQuickWebEngineView::LifecycleState
//      QQuickWebEngineView::recommendedState() const
extern "C" Q_DECL_EXPORT
int ritual_cute_quick_web_view_recommended_state(const QObject *self) {
  return self->property("recommendedState").toInt();
}

//  qint64 QQuickWebEngineView::renderProcessPid() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_quick_web_view_render_process_pid(
    const QObject *self) {
  return self->property("renderProcessPid").toLongLong();
}

//  QQmlComponent *QQuickWebEngineView::touchHandleDelegate()
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_quick_web_view_touch_handle_delegate(QObject *self) {
  QObject *held = self->property("touchHandleDelegate").value<QObject *>();
  CuteWebViewUsers::all()->note(self, held);
  return held;
}

//  QQuickWebEngineFrame QQuickWebEngineView::mainFrame()
extern "C" Q_DECL_EXPORT
void *ritual_cute_quick_web_view_main_frame(const QObject *self) {
  return cuteWebFrameOf(self->property("mainFrame"));
}

//  void QQuickWebEngineView::setUrl(const QUrl &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_set_url(QObject *self, const QUrl *value) {
  self->setProperty("url", *value);
}

//  void QQuickWebEngineView::setZoomFactor(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_set_zoom_factor(
    QObject *self,
    double value) {
  self->setProperty("zoomFactor", value);
}

//  void QQuickWebEngineView::setBackgroundColor(const QColor &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_set_background_color(
    QObject *self,
    const QColor *value) {
  self->setProperty("backgroundColor", *value);
}

//  void QQuickWebEngineView::setAudioMuted(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_set_audio_muted(QObject *self, bool value) {
  self->setProperty("audioMuted", value);
}

//  void QQuickWebEngineView::setWebChannelWorld(uint value)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_set_web_channel_world(
    QObject *self,
    uint value) {
  self->setProperty("webChannelWorld", value);
}

//  void QQuickWebEngineView::setLifecycleState(LifecycleState state)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_set_lifecycle_state(
    QObject *self,
    int state) {
  self->setProperty("lifecycleState", state);
}

//  void QQuickWebEngineView::setProfile(QQuickWebEngineProfile *value), by
//      the property
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWebEngineView10setProfileEP22QQuickWebEngineProfile(
    QObject *self,
    QObject *value) {
  CuteWebViewUsers::all()->see(self);
  cuteWebViewSet(self, "profile", value);
  CuteWebViewUsers::all()->look();
}

//  void QQuickWebEngineView::setWebChannel(QQmlWebChannel *value), by the
//      property
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWebEngineView13setWebChannelEP14QQmlWebChannel(
    QObject *self,
    QObject *value) {
  CuteWebViewUsers::all()->note(self, value);
  cuteWebViewSet(self, "webChannel", value);
}

//  void QQuickWebEngineView::setInspectedView(QQuickWebEngineView *value),
//      by the property
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWebEngineView16setInspectedViewEPS_(
    QObject *self,
    QObject *value) {
  cuteWebViewSet(self, "inspectedView", value);
}

//  void QQuickWebEngineView::setDevToolsView(QQuickWebEngineView *value), by
//      the property
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWebEngineView15setDevToolsViewEPS_(
    QObject *self,
    QObject *value) {
  cuteWebViewSet(self, "devToolsView", value);
}

//  void QQuickWebEngineView::setTouchHandleDelegate(QQmlComponent *value),
//      by the property
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickWebEngineView22setTouchHandleDelegateEP13QQmlComponent(
    QObject *self,
    QObject *value) {
  CuteWebViewUsers::all()->note(self, value);
  cuteWebViewSet(self, "touchHandleDelegate", value);
}

//  void QQuickWebEngineView::runJavaScript(const QString &script, quint32
//      worldId, const QJSValue &callback)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_run_java_script(
    QObject *self,
    const QString *script,
    uint worldId,
    const QJSValue *callback) {
  cuteWebViewRun(
      self, "runJavaScript", cuteGiven("QString", script),
      cuteGiven("uint", &worldId), cuteGiven("QJSValue", callback));
}

//  void QQuickWebEngineView::loadHtml(const QString &html, const QUrl
//      &baseUrl)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_load_html(
    QObject *self,
    const QString *html,
    const QUrl *baseUrl) {
  cuteWebViewRun(
      self, "loadHtml", cuteGiven("QString", html),
      cuteGiven("QUrl", baseUrl));
}

//  void QQuickWebEngineView::goBack()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_go_back(QObject *self) {
  cuteWebViewRun(self, "goBack");
}

//  void QQuickWebEngineView::goForward()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_go_forward(QObject *self) {
  cuteWebViewRun(self, "goForward");
}

//  void QQuickWebEngineView::reload()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_reload(QObject *self) {
  cuteWebViewRun(self, "reload");
}

//  void QQuickWebEngineView::reloadAndBypassCache()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_reload_and_bypass_cache(QObject *self) {
  cuteWebViewRun(self, "reloadAndBypassCache");
}

//  void QQuickWebEngineView::stop()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_stop(QObject *self) {
  cuteWebViewRun(self, "stop");
}

//  void QQuickWebEngineView::fullScreenCancelled()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_full_screen_cancelled(QObject *self) {
  cuteWebViewRun(self, "fullScreenCancelled");
}

//  void QQuickWebEngineView::goBackOrForward(int index)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_go_back_or_forward(
    QObject *self,
    int index) {
  cuteWebViewRun(self, "goBackOrForward", cuteGiven("int", &index));
}

//  void QQuickWebEngineView::setActiveFocusOnPress(bool arg)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_set_active_focus_on_press(
    QObject *self,
    bool value) {
  self->setProperty("activeFocusOnPress", value);
}

//  void QQuickWebEngineView::findText(const QString &subString, FindFlags
//      options, const QJSValue &callback)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_find_text(
    QObject *self,
    const QString *subString,
    int options,
    const QJSValue *callback) {
  cuteWebViewRun(
      self, "findText", cuteGiven("QString", subString),
      cuteGiven("FindFlags", &options),
      cuteGiven("QJSValue", callback));
}

//  void QQuickWebEngineView::grantFeaturePermission(const QUrl
//      &securityOrigin, Feature, bool granted)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_grant_feature_permission(
    QObject *self,
    const QUrl *securityOrigin,
    int feature,
    bool granted) {
  cuteWebViewRun(
      self, "grantFeaturePermission", cuteGiven("QUrl", securityOrigin),
      cuteGiven("QQuickWebEngineView::Feature", &feature),
      cuteGiven("bool", &granted));
}

//  void QQuickWebEngineView::triggerWebAction(WebAction action)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_trigger_web_action(
    QObject *self,
    int action) {
  cuteWebViewRun(
      self, "triggerWebAction", cuteGiven("WebAction", &action));
}

//  void QQuickWebEngineView::printToPdf(const QString &filePath,
//      PrintedPageSizeId pageSizeId, PrintedPageOrientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_print_to_pdf(
    QObject *self,
    const QString *filePath,
    int pageSizeId,
    int orientation) {
  cuteWebViewRun(
      self, "printToPdf", cuteGiven("QString", filePath),
      cuteGiven("PrintedPageSizeId", &pageSizeId),
      cuteGiven("PrintedPageOrientation", &orientation));
}

//  void QQuickWebEngineView::replaceMisspelledWord(const QString
//      &replacement)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_replace_misspelled_word(
    QObject *self,
    const QString *replacement) {
  cuteWebViewRun(
      self, "replaceMisspelledWord", cuteGiven("QString", replacement));
}

//  void QQuickWebEngineView::save(const QString &filePath,
//      QWebEngineDownloadRequest::SavePageFormat format) const
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_save(
    QObject *self,
    const QString *filePath,
    int format) {
  cuteWebViewRun(
      self, "save", cuteGiven("QString", filePath),
      cuteGiven("QWebEngineDownloadRequest::SavePageFormat", &format));
}

//  QQuickWebEngineAction *QQuickWebEngineView::action(WebAction action)
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_quick_web_view_action(QObject *self, int action) {
  QObject *out = nullptr;
  QMetaObject::invokeMethod(
      self, "action", Qt::DirectConnection,
      QGenericReturnArgument("QQuickWebEngineAction*", &out),
      cuteGiven("WebAction", &action));
  return out;
}

//  void QQuickWebEngineView::acceptAsNewWindow(QWebEngineNewWindowRequest
//      *request)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_view_accept_as_new_window(
    QObject *self,
    QWebEngineNewWindowRequest *request) {
  cuteWebViewRun(
      self, "acceptAsNewWindow",
      cuteGiven("QWebEngineNewWindowRequest*", &request));
}

//  QQuickWebEngineFrame QQuickWebEngineView::findFrameByName(const QString
//      &name)
extern "C" Q_DECL_EXPORT
void *ritual_cute_quick_web_view_find_frame_by_name(
    QObject *self,
    const QString *name) {
  QVariant out = self->property("mainFrame");
  QMetaObject::invokeMethod(
      self, "findFrameByName", Qt::DirectConnection,
      QGenericReturnArgument("QQuickWebEngineFrame", out.data()),
      cuteGiven("QString", name));
  return cuteWebFrameOf(out);
}

//  Written for QQuickWebEngineProfile.deleteLater: see cuteSpareWebProfile
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_profile_spare(QObject *self) {
  cuteSpareWebProfile(self);
}
