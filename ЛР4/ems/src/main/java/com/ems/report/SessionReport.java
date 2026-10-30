package com.ems.report;

import com.ems.entity.SessionEntity;
import io.jmix.reports.annotation.BandDef;
import io.jmix.reports.annotation.DataSetDef;
import io.jmix.reports.annotation.DataSetDelegate;
import io.jmix.reports.annotation.EntityParameterDef;
import io.jmix.reports.annotation.InputParameterDef;
import io.jmix.reports.annotation.ReportDef;
import io.jmix.reports.annotation.TemplateDef;
import io.jmix.reports.entity.DataSetType;
import io.jmix.reports.entity.ParameterType;
import io.jmix.reports.entity.ReportOutputType;
import io.jmix.reports.yarg.loaders.ReportDataLoader;
import org.springframework.stereotype.Component;

import java.util.List;
import java.util.Map;

/**
 * Отчёт по сеансу мониторинга. Модуль JMIX Reports находит его как бин Spring
 * с аннотацией @ReportDef. Бэнды: Session — сведения и итоги (одна строка),
 * Emotions — распознанные эмоции, Summary — сводка по эмоциям.
 */
@Component
@ReportDef(name = "Отчёт по сеансу мониторинга", code = SessionReport.CODE)
@InputParameterDef(alias = SessionReport.PARAM, name = "Сеанс", required = true,
        type = ParameterType.ENTITY,
        entity = @EntityParameterDef(entityClass = SessionEntity.class))
@BandDef(name = "Root", root = true)
@BandDef(name = "Session", parent = "Root",
        dataSets = @DataSetDef(name = "session", type = DataSetType.DELEGATE))
@BandDef(name = "Emotions", parent = "Root",
        dataSets = @DataSetDef(name = "emotions", type = DataSetType.DELEGATE))
@BandDef(name = "Summary", parent = "Root",
        dataSets = @DataSetDef(name = "summary", type = DataSetType.DELEGATE))
@TemplateDef(code = "DEFAULT", isDefault = true, outputType = ReportOutputType.DOCX,
        filePath = "com/ems/report/session-report.docx",
        outputNamePattern = "session-report.docx")
public class SessionReport {

    public static final String CODE = "session-report";
    public static final String PARAM = "session";

    private final SessionReportCalculator calculator;

    public SessionReport(SessionReportCalculator calculator) {
        this.calculator = calculator;
    }

    @DataSetDelegate(name = "session")
    public ReportDataLoader sessionLoader() {
        return (query, parentBand, params) -> List.of(calculator.header(session(params)));
    }

    @DataSetDelegate(name = "emotions")
    public ReportDataLoader emotionsLoader() {
        return (query, parentBand, params) -> calculator.emotions(session(params));
    }

    @DataSetDelegate(name = "summary")
    public ReportDataLoader summaryLoader() {
        return (query, parentBand, params) -> calculator.summary(session(params));
    }

    private static SessionEntity session(Map<String, Object> params) {
        return (SessionEntity) params.get(PARAM);
    }
}
