//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P227): the widget of a layout item, and whether it is there still. A
//  QWidgetItem has nothing but the address of its widget, and reads through
//  it in nearly every function. Qt sets that to null as the widget goes, for
//  one QWidgetItemV2 of each widget, and tells no other item: not a plain
//  QWidgetItem, as a program makes and 'QLayout::replaceWidget' too, nor a
//  second QWidgetItemV2. In a layout this hardly shows, as a widget takes its
//  item out of the layout of its parent; an item taken out is read later.
//
//  So each item for a widget that Python makes or comes to hold is noted
//  here with a QPointer of its widget, until its destructor runs. See
//  'LayoutUgly', which asks before each function that reads the widget.
#include <QtCore/qhash.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpointer.h>
#include <QtWidgets/qformlayout.h>
#include <QtWidgets/qlayout.h>
#include <QtWidgets/qlayoutitem.h>
#include <QtWidgets/qwidget.h>

namespace {

//  The widget of an item is a protected member, which a class built on
//  QWidgetItem may name. No object is made of this one.
struct CuteOpened : QWidgetItem {
  static constexpr QWidget *QWidgetItem::*member() { return &CuteOpened::wid; }
};

//  The same for a protected function of QLayout.
struct CuteOpenedLayout : QLayout {
  static void addChild(QLayout *layout, QWidget *widget) {
    (layout->*&CuteOpenedLayout::addChildWidget)(widget);
  }
};

//  The items noted. Never removed: an item may go after the static objects.
struct CuteNoted {
  QMutex lock;
  QHash<const QWidgetItem *, QPointer<QWidget>> widgets;
};

CuteNoted &cuteNoted() {
  static CuteNoted *const noted = new CuteNoted;
  return *noted;
}

}  // namespace

//  Whether the widget of an item is there. Of one that goes now, as it takes
//  its item out of the layout, it is not.
bool cuteHasWidget(const QWidgetItem *item) {
  if (!(item->*CuteOpened::member()))
    return false;
  CuteNoted &noted = cuteNoted();
  const QMutexLocker locker(&noted.lock);
  const auto found = noted.widgets.constFind(item);
  return found == noted.widgets.constEnd() || !found->isNull();
}

//  Notes the widget an item has now. 'anew' for one that was given another;
//  else one noted before stays as it is, since its widget may be gone.
void cuteNoteWidget(QWidgetItem *item, bool anew) {
  CuteNoted &noted = cuteNoted();
  const QMutexLocker locker(&noted.lock);
  if (anew || !noted.widgets.contains(item))
    noted.widgets.insert(item, item->*CuteOpened::member());
}

//  An item goes: called by the destructor of each class that tells of it.
void cuteForgetWidget(const QWidgetItem *item) {
  CuteNoted &noted = cuteNoted();
  const QMutexLocker locker(&noted.lock);
  noted.widgets.remove(item);
}

//  Whether an item is one for a widget that is gone.
static bool cuteLacksWidget(const QLayoutItem *item) {
  const auto *widget = dynamic_cast<const QWidgetItem *>(item);
  return widget && !cuteHasWidget(widget);
}

//  Whether an item can be read: false for one for a widget that is gone.
extern "C" Q_DECL_EXPORT
bool ritual_cute_layout_item_has_widget(const QLayoutItem *item) {
  return !cuteLacksWidget(item);
}

//  By hand on 2026-12-24 (the ledger's P282): which class of Qt an item is
//  of, as Qt hands each one out as a QLayoutItem; 0 for none of these.
extern "C" Q_DECL_EXPORT
int ritual_cute_layout_item_kind(const QLayoutItem *item) {
  if (dynamic_cast<const QWidgetItemV2 *>(item)) return 1;
  if (dynamic_cast<const QWidgetItem *>(item)) return 2;
  if (dynamic_cast<const QSpacerItem *>(item)) return 3;
  return 0;
}

//  The QLayout an item is, or null for none.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_layout_of_item(QLayoutItem *item) {
  return dynamic_cast<QLayout *>(item);
}

//  Takes a widget that goes out of a layout, or of one inside of it, as Qt
//  does where the layout is in a window: by the window, which is told of it.
static bool cuteTakeWidgetOut(QLayout *layout, const QObject *widget) {
#if QT_CONFIG(menubar)
  if (layout->menuBar() == widget) {
    layout->setMenuBar(nullptr);
    return true;
  }
#endif  // QT_CONFIG(menubar)
  for (int place = 0; QLayoutItem *item = layout->itemAt(place); ++place) {
    if (item->widget() == widget) {
      delete layout->takeAt(place);
      layout->invalidate();
      return true;
    }
    QLayout *inner = item->layout();
    if (inner && cuteTakeWidgetOut(inner, widget))
      return true;
  }
  return false;
}

//  Has a layout that is in no window yet let go of a widget it was handed,
//  and of the label Qt made for it in a QFormLayout, as they go. Nobody told
//  it, whatever parent the widget has: the next use of the layout read freed
//  memory. By hand on 2026-12-23 (the ledger's P243). See 'Ugly.call'.
extern "C" Q_DECL_EXPORT
void ritual_cute_layout_hears(QLayout *layout, QWidget *widget) {
  if (layout->parentWidget())
    return;
  const auto hear = [layout](QWidget *each) {
    if (!each)
      return;
    //  One put in twice is heard twice, and taken out once.
    QObject::connect(
        each, &QObject::destroyed, layout,
        [layout](const QObject *gone) { cuteTakeWidgetOut(layout, gone); },
        Qt::DirectConnection);
  };
  hear(widget);
#if QT_CONFIG(formlayout)
  if (const auto *form = qobject_cast<const QFormLayout *>(layout))
    hear(form->labelForField(widget));
#endif  // QT_CONFIG(formlayout)
}

//  Looks at an item, which is no layout, before a layout is handed it, and
//  does what 'QLayout::addWidget' does with the widget of one: it is taken
//  out of the layout it was in, and shown with the others. Gives
//  - 0 where the layout may have the item,
//  - 1 where its widget is gone,
//  - 2 where the layout is inside of its widget, and
//  - 3 where its widget has another parent than the widgets of the layout:
//    nothing was done, as Python is to know of the new one; see
//    'QLayout._newItem'.
extern "C" Q_DECL_EXPORT
int ritual_cute_layout_look_at_new(QLayout *layout, QLayoutItem *item) {
  if (cuteLacksWidget(item))
    return 1;
  QWidget *widget = item->widget();
  if (!widget)
    return 0;
  if (const QWidget *window = layout->parentWidget()) {
    if (widget->isAncestorOf(window))
      return 2;
    if (widget->parentWidget() != window)
      return 3;
  }
  CuteOpenedLayout::addChild(layout, widget);
  ritual_cute_layout_hears(layout, widget);
  return 0;
}

//  Removes an item taken out of its layout, which Python owns. Qt's
//  '~QWidgetItemV2' reads through the address of the widget, so that is
//  taken from it first where the widget is gone.
extern "C" Q_DECL_EXPORT
void ritual_cute_layout_item_remove(QLayoutItem *item) {
  auto *widget = dynamic_cast<QWidgetItem *>(item);
  if (widget && !cuteHasWidget(widget))
    widget->*CuteOpened::member() = nullptr;
  delete item;
}
