//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomTabStops, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomTabStops::DomTabStops()
extern "C" Q_DECL_EXPORT
DomTabStops *ritual_cute_dom_tab_stops_new() {
  return new DomTabStops();
}

//  DomTabStops::~DomTabStops()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_tab_stops_delete(DomTabStops *self) {
  delete self;
}

//  void DomTabStops::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_tab_stops_read(
    DomTabStops *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomTabStops::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_tab_stops_write(
    const DomTabStops *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QStringList DomTabStops::elementTabStop() const
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_dom_tab_stops_elementTabStop(
    const DomTabStops *self) {
  return new QStringList(self->elementTabStop());
}

//  void DomTabStops::setElementTabStop(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_tab_stops_setElementTabStop(
    DomTabStops *self,
    const QStringList *a) {
  self->setElementTabStop(*a);
}
