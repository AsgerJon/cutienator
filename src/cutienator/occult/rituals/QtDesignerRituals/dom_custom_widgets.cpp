//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomCustomWidgets, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomCustomWidgets::DomCustomWidgets()
extern "C" Q_DECL_EXPORT
DomCustomWidgets *ritual_cute_dom_custom_widgets_new() {
  return new DomCustomWidgets();
}

//  DomCustomWidgets::~DomCustomWidgets()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widgets_delete(DomCustomWidgets *self) {
  delete self;
}

//  void DomCustomWidgets::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widgets_read(
    DomCustomWidgets *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomCustomWidgets::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widgets_write(
    const DomCustomWidgets *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomCustomWidget *> DomCustomWidgets::elementCustomWidget() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_custom_widgets_elementCustomWidget_count(
    const DomCustomWidgets *self) {
  return int(self->elementCustomWidget().size());
}

//  QList<DomCustomWidget *> DomCustomWidgets::elementCustomWidget() const: one of them
extern "C" Q_DECL_EXPORT
DomCustomWidget *ritual_cute_dom_custom_widgets_elementCustomWidget_at(
    const DomCustomWidgets *self,
    int place) {
  const QList<DomCustomWidget *> list = self->elementCustomWidget();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomCustomWidgets::setElementCustomWidget(const QList<DomCustomWidget *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_custom_widgets_setElementCustomWidget(
    DomCustomWidgets *self,
    DomCustomWidget *const *items,
    int count) {
  QList<DomCustomWidget *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementCustomWidget(list);
}
