//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomConnections, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomConnections::DomConnections()
extern "C" Q_DECL_EXPORT
DomConnections *ritual_cute_dom_connections_new() {
  return new DomConnections();
}

//  DomConnections::~DomConnections()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connections_delete(DomConnections *self) {
  delete self;
}

//  void DomConnections::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connections_read(
    DomConnections *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomConnections::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connections_write(
    const DomConnections *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomConnection *> DomConnections::elementConnection() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_connections_elementConnection_count(
    const DomConnections *self) {
  return int(self->elementConnection().size());
}

//  QList<DomConnection *> DomConnections::elementConnection() const: one of them
extern "C" Q_DECL_EXPORT
DomConnection *ritual_cute_dom_connections_elementConnection_at(
    const DomConnections *self,
    int place) {
  const QList<DomConnection *> list = self->elementConnection();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomConnections::setElementConnection(const QList<DomConnection *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connections_setElementConnection(
    DomConnections *self,
    DomConnection *const *items,
    int count) {
  QList<DomConnection *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementConnection(list);
}
