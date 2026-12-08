//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartconfig_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25, again on 2026-11-30: Qt's header
//  defines the static member 'ChartConfig::m_instance' of its exported
//  class in the header itself, which outside QtCharts on Windows is a
//  definition of a member imported from a DLL, and no compiler takes it.
//  On Windows this file therefore declares the class as Qt's header does,
//  without that line, and the rituals reach Qt's own exported members.
//  Kept as it is when the generator runs again.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#if defined(Q_OS_WIN)
//  Qt's own declaration of the class, from
//  QtCharts/6.12.0/QtCharts/private/chartconfig_p.h, without its line
//  'ChartConfig *ChartConfig::m_instance = 0;': there the class is
//  imported from Qt's library, and its static member, which that
//  library exports, is not to be defined again.
//  Copyright (C) The Qt Company Ltd. It stays under the license of the
//  file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
QT_BEGIN_NAMESPACE

class Q_CHARTS_EXPORT ChartConfig
{
private:
    ChartConfig() {
        m_instance = this;
    }
public:
    static ChartConfig *instance() {
        if (!m_instance) {
            m_instance = new ChartConfig();
        }
        return m_instance;
    }

private:
    static ChartConfig *m_instance;
};

QT_END_NAMESPACE
#else
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/chartconfig_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif  // defined(Q_OS_WIN)

//  ChartConfig::ChartConfig()
extern "C" Q_DECL_EXPORT
ChartConfig *ritual_ZN11ChartConfigC1Ev() {
  return new ChartConfig();
}

//  ChartConfig *ChartConfig::instance()
extern "C" Q_DECL_EXPORT
ChartConfig *ritual_ZN11ChartConfig8instanceEv() {
  return ChartConfig::instance();
}

//  ChartConfig::~ChartConfig()
extern "C" Q_DECL_EXPORT
void ritual_ZN11ChartConfigD1Ev(ChartConfig *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ChartConfig::ChartConfig(const ChartConfig &other)
extern "C" Q_DECL_EXPORT
ChartConfig *ritual_ZN11ChartConfigC1ERKS_(const ChartConfig *other) {
  return new ChartConfig(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ChartConfig, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ChartConfig() {
  return new QMetaType(QMetaType::fromType<ChartConfig>());
}
